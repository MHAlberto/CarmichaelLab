//! Dataset A, B, and C parallel generators with chunked CSV output and checkpoints.
use std::collections::BTreeSet;
use std::fs::{self, File, OpenOptions};
use std::io::{BufWriter, Write};
use std::path::Path;
use std::time::Instant;

use rayon::prelude::*;

use crate::arithmetic::Sieve;
use crate::checkpoint::{load_checkpoint, save_checkpoint, DatasetCheckpoint};
use crate::factorization::factorize_sieve;
use crate::features::{build_feature_row, CSV_HEADER};
use crate::pomerance::compute_pomerance_obstructions;
use crate::totient::totient_factorization;

/// Simple deterministic xorshift64* PRNG for reproducible Dataset C supports.
struct Rng64(u64);
impl Rng64 {
    fn next_u64(&mut self) -> u64 {
        let mut x = self.0;
        x ^= x >> 12;
        x ^= x << 25;
        x ^= x >> 27;
        self.0 = x;
        x.wrapping_mul(0x2545F4914F6CDD1D)
    }
    fn gen_range(&mut self, upper: usize) -> usize {
        (self.next_u64() as usize) % upper
    }
}

/// Dataset A: consecutive integers 1 <= n <= limit, resumable in chunks.
pub fn generate_dataset_a(
    limit: u64,
    chunk_size: u64,
    max_divisors: u128,
    out_csv: &Path,
    ckpt_path: &Path,
) -> std::io::Result<DatasetCheckpoint> {
    let t0 = Instant::now();
    let sieve = Sieve::new((limit as usize).max(1000) + 16);
    if let Some(p) = out_csv.parent() {
        fs::create_dir_all(p)?;
    }

    let mut ckpt = load_checkpoint(ckpt_path).unwrap_or(DatasetCheckpoint {
        dataset: "A".to_string(),
        last_completed_end: 0,
        total_rows: 0,
        incomplete_rows: 0,
        elapsed_seconds: 0.0,
    });

    if ckpt.last_completed_end == 0 {
        let mut f = File::create(out_csv)?;
        writeln!(f, "{CSV_HEADER}")?;
    }

    let mut start = ckpt.last_completed_end + 1;
    while start <= limit {
        let end = (start + chunk_size - 1).min(limit);
        let rows: Vec<_> = (start..=end)
            .into_par_iter()
            .map(|n| {
                let fac = factorize_sieve(n, &sieve);
                build_feature_row("A", "consecutive", &fac, String::new(), &sieve, max_divisors, n <= 2000)
            })
            .collect();

        let file = OpenOptions::new().append(true).open(out_csv)?;
        let mut writer = BufWriter::new(file);
        let mut inc = 0u64;
        for r in &rows {
            if r.computation_complete == 0 {
                inc += 1;
            }
            writeln!(writer, "{}", r.to_csv_line())?;
        }
        writer.flush()?;

        ckpt.last_completed_end = end;
        ckpt.total_rows += rows.len() as u64;
        ckpt.incomplete_rows += inc;
        ckpt.elapsed_seconds = t0.elapsed().as_secs_f64();
        save_checkpoint(ckpt_path, &ckpt)?;
        start = end + 1;
    }
    Ok(ckpt)
}

/// Dataset B: squares n = a^2 for all squarefree 1 <= a <= limit (LEM-008 reduction).
pub fn generate_dataset_b(
    a_limit: u64,
    chunk_size: u64,
    max_divisors: u128,
    out_csv: &Path,
    ckpt_path: &Path,
) -> std::io::Result<DatasetCheckpoint> {
    let t0 = Instant::now();
    let sieve = Sieve::new((a_limit as usize).max(1000) + 16);
    if let Some(p) = out_csv.parent() {
        fs::create_dir_all(p)?;
    }

    let mut ckpt = load_checkpoint(ckpt_path).unwrap_or(DatasetCheckpoint {
        dataset: "B".to_string(),
        last_completed_end: 0,
        total_rows: 0,
        incomplete_rows: 0,
        elapsed_seconds: 0.0,
    });

    if ckpt.last_completed_end == 0 {
        let mut f = File::create(out_csv)?;
        writeln!(f, "{CSV_HEADER}")?;
    }

    let mut start = ckpt.last_completed_end + 1;
    while start <= a_limit {
        let end = (start + chunk_size - 1).min(a_limit);
        let sqfree_chunk: Vec<u64> = (start..=end)
            .filter(|&a| sieve.is_squarefree(a as usize))
            .collect();

        let rows: Vec<_> = sqfree_chunk
            .into_par_iter()
            .map(|a| {
                let fac_a = factorize_sieve(a, &sieve);
                // n = a^2 => double every prime exponent directly (no re-factorization!)
                let fac_n: Vec<(u64, u32)> = fac_a.into_iter().map(|(p, e)| (p, 2 * e)).collect();
                build_feature_row("B", "squarefree_sq", &fac_n, a.to_string(), &sieve, max_divisors, a <= 2000)
            })
            .collect();

        let file = OpenOptions::new().append(true).open(out_csv)?;
        let mut writer = BufWriter::new(file);
        let mut inc = 0u64;
        for r in &rows {
            if r.computation_complete == 0 {
                inc += 1;
            }
            writeln!(writer, "{}", r.to_csv_line())?;
        }
        writer.flush()?;

        ckpt.last_completed_end = end;
        ckpt.total_rows += rows.len() as u64;
        ckpt.incomplete_rows += inc;
        ckpt.elapsed_seconds = t0.elapsed().as_secs_f64();
        save_checkpoint(ckpt_path, &ckpt)?;
        start = end + 1;
    }
    Ok(ckpt)
}

/// Dataset C: ~10,000 specialized prime supports n = (prod_{p in S} p)^2.
pub fn generate_dataset_c(
    target_count: usize,
    max_divisors: u128,
    seed: u64,
    out_csv: &Path,
    ckpt_path: &Path,
) -> std::io::Result<DatasetCheckpoint> {
    let t0 = Instant::now();
    let sieve = Sieve::new(200_000);
    if let Some(p) = out_csv.parent() {
        fs::create_dir_all(p)?;
    }

    let mut seen: BTreeSet<Vec<u64>> = BTreeSet::new();
    let mut configs: Vec<(&'static str, Vec<u64>)> = Vec::with_capacity(target_count);

    fn push_cfg(
        seen: &mut BTreeSet<Vec<u64>>,
        configs: &mut Vec<(&'static str, Vec<u64>)>,
        family: &'static str,
        mut sup: Vec<u64>,
    ) {
        sup.sort_unstable();
        sup.dedup();
        if !sup.is_empty() && seen.insert(sup.clone()) {
            configs.push((family, sup));
        }
    }

    // 1. Consecutive prime prefixes (k = 1..=14)
    for k in 1..=14 {
        let sup: Vec<u64> = sieve.primes[..k].iter().map(|&p| p as u64).collect();
        push_cfg(&mut seen, &mut configs, "prefix", sup);
    }

    // 2. Prefix with 1 or 2 missing primes (gaps in prefix)
    for k in 3..=12 {
        let base: Vec<u64> = sieve.primes[..k].iter().map(|&p| p as u64).collect();
        for drop_i in 0..k {
            let mut s = base.clone();
            s.remove(drop_i);
            push_cfg(&mut seen, &mut configs, "prefix_gap1", s);
        }
        for i in 0..k {
            for j in (i + 1)..k {
                let mut s = base.clone();
                s.remove(j);
                s.remove(i);
                push_cfg(&mut seen, &mut configs, "prefix_gap2", s);
            }
        }
    }

    // 3. Sylvester / Carmichael-Klee forced-closure families (starting from {2}, {2,3}, {2,3,7,43}, ...)
    push_cfg(&mut seen, &mut configs, "closure_sylvester", vec![2, 3, 7, 43]);
    push_cfg(&mut seen, &mut configs, "closure_sylvester", vec![2, 3, 5, 7, 13, 43]);
    push_cfg(&mut seen, &mut configs, "closure_sylvester", vec![2, 3, 5, 7, 11, 13, 19, 31, 37, 43]);

    // 4. Greedy low-obstruction closure trajectories (add first failure prime iteratively!)
    let mut rng = Rng64(seed);
    for trial in 0..400 {
        let mut sup: Vec<u64> = vec![2, 3];
        // Add 1 or 2 random seed primes from first 30 primes
        let extra_cnt = 1 + rng.gen_range(2);
        for _ in 0..extra_cnt {
            let p = sieve.primes[2 + rng.gen_range(35)] as u64;
            if !sup.contains(&p) {
                sup.push(p);
            }
        }
        sup.sort_unstable();
        push_cfg(&mut seen, &mut configs, "greedy_closure", sup.clone());
        for _step in 0..6 {
            let fac_n: Vec<(u64, u32)> = sup.iter().map(|&p| (p, 2)).collect();
            let phi_fac = totient_factorization(&fac_n, &sieve);
            let pom = compute_pomerance_obstructions(&fac_n, &phi_fac, &sieve, 50_000, true);
            if !pom.computation_complete || pom.first_failure_prime == 0 || sup.len() >= 10 {
                break;
            }
            let next_p = if trial % 2 == 0 {
                pom.first_failure_prime
            } else {
                // Pick the largest ACTUAL prime witness <= 100_000 (never clamp a prime to composite 100_000!)
                pom.witnesses
                    .iter()
                    .rev()
                    .copied()
                    .find(|&w| w <= 100_000 && sieve.is_prime_fast(w))
                    .unwrap_or(0)
            };
            if next_p == 0 || !sieve.is_prime_fast(next_p) || sup.contains(&next_p) {
                break;
            }
            sup.push(next_p);
            sup.sort_unstable();
            push_cfg(&mut seen, &mut configs, "greedy_closure", sup.clone());
        }
    }

    // 4b. Adversarial safe-prime supports (p = 2q+1 with q prime => minimal tau(p-1)=4)
    let safe_primes: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .filter(|&p| p >= 5 && sieve.is_prime_fast(((p - 1) / 2) as u64))
        .map(|p| p as u64)
        .collect();
    if safe_primes.len() >= 50 {
        for _ in 0..3500 {
            let sz = 2 + rng.gen_range(4); // 2..=5 safe primes
            let mut sup = Vec::with_capacity(sz + 2);
            let prefix_mode = rng.gen_range(3);
            if prefix_mode == 1 {
                sup.push(2);
            } else if prefix_mode == 2 {
                sup.push(2);
                sup.push(3);
            }
            for _ in 0..sz {
                sup.push(safe_primes[rng.gen_range(safe_primes.len().min(600))]);
            }
            push_cfg(&mut seen, &mut configs, "safe_prime_adv", sup);
        }
    }

    // 4c. Low-v2/v3 adversarial supports (p = 11 mod 12 => 4 nmid p-1 and 3 nmid p-1)
    let low_mod12_primes: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .filter(|&p| p >= 11 && p % 12 == 11)
        .map(|p| p as u64)
        .collect();
    if low_mod12_primes.len() >= 50 {
        for _ in 0..3500 {
            let sz = 2 + rng.gen_range(4);
            let mut sup = Vec::with_capacity(sz + 1);
            if rng.gen_range(2) == 0 {
                sup.push(2);
            }
            for _ in 0..sz {
                sup.push(low_mod12_primes[rng.gen_range(low_mod12_primes.len().min(1000))]);
            }
            push_cfg(&mut seen, &mut configs, "low_mod12_adv", sup);
        }
    }

    // 5. Prefix + extra random primes (many-prime and mixed supports)
    while configs.len() < target_count {
        let mode = rng.gen_range(4);
        match mode {
            0 => {
                // Prefix of length 2..=6 + 1..=3 primes from first 500 primes
                let pref = 2 + rng.gen_range(5);
                let mut sup: Vec<u64> = sieve.primes[..pref].iter().map(|&p| p as u64).collect();
                let extra = 1 + rng.gen_range(3);
                for _ in 0..extra {
                    sup.push(sieve.primes[pref + rng.gen_range(500)] as u64);
                }
                push_cfg(&mut seen, &mut configs, "prefix_plus_rand", sup);
            }
            1 => {
                // Pure reproducible random support of size 2..=7 from first 1500 primes
                let sz = 2 + rng.gen_range(6);
                let mut sup = Vec::with_capacity(sz);
                for _ in 0..sz {
                    sup.push(sieve.primes[rng.gen_range(1500)] as u64);
                }
                push_cfg(&mut seen, &mut configs, "random_support", sup);
            }
            2 => {
                // Many-prime supports of size 7..=10 from first 120 primes (tractable phi_tau)
                let sz = 7 + rng.gen_range(4);
                let mut sup = Vec::with_capacity(sz);
                for _ in 0..sz {
                    sup.push(sieve.primes[rng.gen_range(120)] as u64);
                }
                push_cfg(&mut seen, &mut configs, "many_primes", sup);
            }
            _ => {
                // Odd-only supports (missing 2) or missing 3, size 2..=6
                let sz = 2 + rng.gen_range(5);
                let mut sup = Vec::with_capacity(sz);
                for _ in 0..sz {
                    sup.push(sieve.primes[1 + rng.gen_range(400)] as u64);
                }
                push_cfg(&mut seen, &mut configs, "missing_small", sup);
            }
        }
    }
    configs.truncate(target_count);

    let rows: Vec<_> = configs
        .into_par_iter()
        .map(|(fam, sup)| {
            for &p in &sup {
                assert!(sieve.is_prime_fast(p), "Non-prime {} leaked into Dataset C support {:?}", p, sup);
            }
            let fac_n: Vec<(u64, u32)> = sup.iter().map(|&p| (p, 2)).collect();
            let a_big = crate::totient::eval_biguint(&sup.iter().map(|&p| (p, 1)).collect::<Vec<_>>());
            build_feature_row("C", fam, &fac_n, a_big.to_string(), &sieve, max_divisors, true)
        })
        .collect();

    let file = File::create(out_csv)?;
    let mut writer = BufWriter::new(file);
    writeln!(writer, "{CSV_HEADER}")?;
    let mut inc = 0u64;
    for r in &rows {
        if r.computation_complete == 0 {
            inc += 1;
        }
        writeln!(writer, "{}", r.to_csv_line())?;
    }
    writer.flush()?;

    let ckpt = DatasetCheckpoint {
        dataset: "C".to_string(),
        last_completed_end: rows.len() as u64,
        total_rows: rows.len() as u64,
        incomplete_rows: inc,
        elapsed_seconds: t0.elapsed().as_secs_f64(),
    };
    save_checkpoint(ckpt_path, &ckpt)?;
    Ok(ckpt)
}
