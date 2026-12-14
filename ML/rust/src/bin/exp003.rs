//! EXP-003 Rust exact arithmetic engine:
//! - EXP-003-A: Canonical chain S_k, Pratt-closure check, and M. H. Alberto's R_k / C_k chains.
//! - EXP-003-B: Exhaustive + adversarial search for odd-prime witness absorption decreases (p in W(a^2), B_p(a) = empty).
//! - EXP-003-C: Targeted search for F(a^2) = 1 across safe-prime triples, large 2*p, Fermat subsets, and primorials.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::PathBuf;
use std::time::Instant;

use carmichaellab_rs::arithmetic::factorize_u64;
use pomeranceml_gen::arithmetic::Sieve;
use pomeranceml_gen::factorization::factorize_sieve;
use pomeranceml_gen::totient::{tau_from_factors, totient_factorization};
use rayon::prelude::*;
use serde::Serialize;

/// Compute exact factorization of M(S) = prod_{p in S} p*(p-1) for arbitrary u64 primes in S.
fn m_of_support(sup: &[u64]) -> Vec<(u64, u32)> {
    let mut map: BTreeMap<u64, u32> = BTreeMap::new();
    for &p in sup {
        *map.entry(p).or_insert(0) += 1;
        for (q, e) in factorize_u64(p - 1) {
            *map.entry(q).or_insert(0) += e;
        }
    }
    map.into_iter().collect()
}

/// Merge two sorted prime-power factorizations (multiply).
fn mul_fac(a: &[(u64, u32)], b: &[(u64, u32)]) -> Vec<(u64, u32)> {
    let mut map: BTreeMap<u64, u32> = BTreeMap::new();
    for &(p, e) in a {
        *map.entry(p).or_insert(0) += e;
    }
    for &(p, e) in b {
        *map.entry(p).or_insert(0) += e;
    }
    map.into_iter().collect()
}

/// Compute exact T(S) = {q prime : q-1 | M(S)} and W(a_S^2) = T(S) \ S.
/// Returns (complete, T_S, W_S, tau_M).
fn compute_t_and_w(
    sup: &[u64],
    sieve: &Sieve,
    max_divisors: u128,
) -> (bool, Vec<u64>, Vec<u64>, u128) {
    let phi_fac = m_of_support(sup);
    let tau = tau_from_factors(&phi_fac);
    if tau > max_divisors {
        return (false, Vec::new(), Vec::new(), tau);
    }
    let sup_set: BTreeSet<u64> = sup.iter().copied().collect();
    let mut t_set: Vec<u64> = Vec::new();
    let mut w_set: Vec<u64> = Vec::new();
    let mut overflow = false;

    fn dfs(
        idx: usize,
        cur: u128,
        fac: &[(u64, u32)],
        sup_set: &BTreeSet<u64>,
        sieve: &Sieve,
        t_set: &mut Vec<u64>,
        w_set: &mut Vec<u64>,
        overflow: &mut bool,
    ) {
        if *overflow {
            return;
        }
        if idx == fac.len() {
            if cur >= u64::MAX as u128 {
                *overflow = true;
                return;
            }
            let p = (cur as u64) + 1;
            if sieve.is_prime_fast(p) {
                t_set.push(p);
                if !sup_set.contains(&p) {
                    w_set.push(p);
                }
            }
            return;
        }
        let (q, e) = fac[idx];
        let mut mul = cur;
        for step in 0..=e {
            dfs(idx + 1, mul, fac, sup_set, sieve, t_set, w_set, overflow);
            if step < e {
                match mul.checked_mul(q as u128) {
                    Some(v) => mul = v,
                    None => {
                        *overflow = true;
                        return;
                    }
                }
            }
        }
    }

    dfs(0, 1, &phi_fac, &sup_set, sieve, &mut t_set, &mut w_set, &mut overflow);
    if overflow {
        return (false, Vec::new(), Vec::new(), tau);
    }
    t_set.sort_unstable();
    w_set.sort_unstable();
    (true, t_set, w_set, tau)
}

/// Exact count (with early exit at `stop_at`) of newly born witnesses:
/// B_p(a) = {d + 1 prime : d | phi((ap)^2), d nmid phi(a^2)} when p in W(a^2).
/// Returns (complete, births_found, first_birth_prime).
fn count_new_births_when_absorbed(
    phi_old: &[(u64, u32)],
    p: u64,
    sieve: &Sieve,
    max_divisors: u128,
    stop_at: u64,
) -> (bool, u64, u64) {
    // Factor p*(p-1) and merge with phi_old
    let mut p_fac = factorize_u64(p - 1);
    p_fac = mul_fac(&p_fac, &[(p, 1)]);
    let phi_new = mul_fac(phi_old, &p_fac);
    let tau_new = tau_from_factors(&phi_new);
    if tau_new > max_divisors {
        return (false, 0, 0);
    }

    // Align old exponents with phi_new primes
    let old_map: BTreeMap<u64, u32> = phi_old.iter().copied().collect();
    let aligned: Vec<(u64, u32, u32)> = phi_new
        .iter()
        .map(|&(q, e_new)| (q, *old_map.get(&q).unwrap_or(&0), e_new))
        .collect();

    let mut births: u64 = 0;
    let mut first_birth: u64 = 0;
    let mut overflow = false;

    fn dfs(
        idx: usize,
        cur: u128,
        exceeded: bool,
        aligned: &[(u64, u32, u32)],
        sieve: &Sieve,
        stop_at: u64,
        births: &mut u64,
        first_birth: &mut u64,
        overflow: &mut bool,
    ) {
        if *overflow || *births >= stop_at {
            return;
        }
        if idx == aligned.len() {
            if !exceeded {
                return;
            }
            if cur >= u64::MAX as u128 {
                *overflow = true;
                return;
            }
            let q = (cur as u64) + 1;
            if sieve.is_prime_fast(q) {
                *births += 1;
                if *first_birth == 0 || q < *first_birth {
                    *first_birth = q;
                }
            }
            return;
        }
        let (prime_q, e_old, e_new) = aligned[idx];
        let mut mul = cur;
        for step in 0..=e_new {
            let next_exc = exceeded || (step > e_old);
            dfs(
                idx + 1,
                mul,
                next_exc,
                aligned,
                sieve,
                stop_at,
                births,
                first_birth,
                overflow,
            );
            if *overflow || *births >= stop_at {
                return;
            }
            if step < e_new {
                match mul.checked_mul(prime_q as u128) {
                    Some(v) => mul = v,
                    None => {
                        *overflow = true;
                        return;
                    }
                }
            }
        }
    }

    dfs(
        0,
        1,
        false,
        &aligned,
        sieve,
        stop_at,
        &mut births,
        &mut first_birth,
        &mut overflow,
    );

    if overflow && births == 0 {
        return (false, 0, 0);
    }
    // If we hit stop_at before any overflow, we proved births >= stop_at cleanly!
    if births >= stop_at {
        return (true, births, first_birth);
    }
    (!overflow, births, first_birth)
}

#[derive(Serialize)]
struct CanonicalStep {
    k: usize,
    size_sk: usize,
    max_prime_sk: u64,
    tau_m_sk: String,
    pratt_closed: bool,
    sample_primes: Vec<u64>,
    top_valuations_m_sk: Vec<(u64, u32)>,
}

#[derive(Serialize)]
struct ConservationStep {
    step: usize,
    added_p: u64,
    p_was_in_w: bool,
    size_w: usize,
    size_rk: usize,
    size_ck: usize,
    min_w: u64,
}

#[derive(Serialize)]
struct ConservationRun {
    seed_support: Vec<u64>,
    strategy: String,
    steps: Vec<ConservationStep>,
    order_invariance_verified: bool,
}

#[derive(Serialize)]
struct Exp003AReport {
    canonical_chain: Vec<CanonicalStep>,
    s4_exact_size: usize,
    s4_primes: Vec<u64>,
    s4_m_log10_tau: f64,
    conservation_runs: Vec<ConservationRun>,
}

#[derive(Serialize, Clone)]
struct AbsorptionEvent {
    a_support: Vec<u64>,
    absorbed_p: u64,
    f_before: u64,
    births: u64,
    delta: i64,
    first_birth: u64,
}

#[derive(Serialize)]
struct Exp003BReport {
    exhaustive_a_limit: u64,
    exhaustive_pairs_tested: u64,
    exhaustive_complete_pairs: u64,
    exhaustive_incomplete_pairs: u64,
    exhaustive_decreases_count: u64,
    exhaustive_stagnations_count: u64,
    exhaustive_decreases_examples: Vec<AbsorptionEvent>,
    exhaustive_stagnations_examples: Vec<AbsorptionEvent>,
    adversarial_pairs_tested: u64,
    adversarial_complete_pairs: u64,
    adversarial_incomplete_pairs: u64,
    adversarial_decreases_count: u64,
    adversarial_stagnations_count: u64,
    adversarial_decreases_examples: Vec<AbsorptionEvent>,
    adversarial_stagnations_examples: Vec<AbsorptionEvent>,
}

#[derive(Serialize)]
struct Exp003CReport {
    safe_prime_triples_tested: u64,
    safe_prime_triples_complete: u64,
    safe_prime_triples_f1: Vec<Vec<u64>>,
    safe_prime_triples_min_f: u64,
    safe_prime_triples_f2_count: u64,
    two_times_prime_limit: u64,
    two_times_prime_tested: u64,
    two_times_prime_f1: Vec<u64>,
    fermat_subsets_tested: usize,
    fermat_subsets_results: Vec<(Vec<u64>, bool, u64, u64)>,
    primorials_results: Vec<(usize, bool, u64, u64, String)>,
}

#[derive(Serialize)]
struct Exp003FullReport {
    elapsed_seconds: f64,
    exp_003_a: Exp003AReport,
    exp_003_b: Exp003BReport,
    exp_003_c: Exp003CReport,
}

fn is_pratt_closed(sup: &[u64]) -> bool {
    let set: BTreeSet<u64> = sup.iter().copied().collect();
    for &p in sup {
        for (q, _) in factorize_u64(p - 1) {
            if !set.contains(&q) {
                return false;
            }
        }
    }
    true
}

fn run_exp_003_a(sieve: &Sieve) -> Exp003AReport {
    let mut canonical = Vec::new();
    let mut sk: Vec<u64> = Vec::new();
    let mut s4_primes: Vec<u64> = Vec::new();
    let mut s4_m_log10_tau = 0.0;

    for k in 0..=4 {
        let m_fac = m_of_support(&sk);
        let log10_tau: f64 = m_fac.iter().map(|&(_, e)| ((e as f64) + 1.0).log10()).sum();
        let tau_str = if log10_tau < 18.0 {
            tau_from_factors(&m_fac).to_string()
        } else {
            format!("~10^{:.2}", log10_tau)
        };
        let mut top_vals = m_fac.clone();
        top_vals.sort_by(|a, b| b.1.cmp(&a.1));
        top_vals.truncate(10);

        canonical.push(CanonicalStep {
            k,
            size_sk: sk.len(),
            max_prime_sk: *sk.last().unwrap_or(&0),
            tau_m_sk: tau_str,
            pratt_closed: is_pratt_closed(&sk),
            sample_primes: sk.iter().copied().take(20).collect(),
            top_valuations_m_sk: top_vals,
        });

        if k == 4 {
            s4_primes = sk.clone();
            s4_m_log10_tau = log10_tau;
            break;
        }
        let (comp, next_sk, _, _) = compute_t_and_w(&sk, sieve, 5_000_000);
        assert!(comp, "S_{} must compute completely", k + 1);
        sk = next_sk;
    }

    // M. H. Alberto's conservation chains R_k, C_k from seed supports
    let seeds: Vec<Vec<u64>> = vec![
        vec![2],
        vec![2, 3],
        vec![2, 47],
        vec![2, 47, 4703],
        vec![2, 3, 7, 43],
    ];
    let mut runs = Vec::new();
    for seed in seeds {
        for strategy in ["min_witness", "max_witness"] {
            let mut cur_sup = seed.clone();
            let mut added_set: BTreeSet<u64> = BTreeSet::new();
            let mut steps = Vec::new();
            let (ok0, _, mut cur_w, _) = compute_t_and_w(&cur_sup, sieve, 2_000_000);
            if !ok0 {
                continue;
            }
            for step in 1..=6 {
                if cur_w.is_empty() {
                    break;
                }
                let p_add = if strategy == "min_witness" {
                    cur_w[0]
                } else {
                    *cur_w.iter().rev().find(|&&q| q < 1_000_000).unwrap_or(&cur_w[0])
                };
                let rk_size = cur_w.iter().filter(|&&q| q != p_add).count();
                cur_sup.push(p_add);
                cur_sup.sort_unstable();
                added_set.insert(p_add);
                let (ok, _, next_w, _) = compute_t_and_w(&cur_sup, sieve, 2_000_000);
                if !ok {
                    break;
                }
                let mut ck: BTreeSet<u64> = next_w.iter().copied().collect();
                for &ap in &added_set {
                    ck.insert(ap);
                }
                steps.push(ConservationStep {
                    step,
                    added_p: p_add,
                    p_was_in_w: true,
                    size_w: next_w.len(),
                    size_rk: rk_size,
                    size_ck: ck.len(),
                    min_w: *next_w.first().unwrap_or(&0),
                });
                cur_w = next_w;
            }
            // Verify C_k = T(S_0 U P_k) \ S_0 order-invariance on final set
            let (ok_f, t_final, _, _) = compute_t_and_w(&cur_sup, sieve, 2_000_000);
            let s0_set: BTreeSet<u64> = seed.iter().copied().collect();
            let t_minus_s0 = t_final.iter().filter(|&&q| !s0_set.contains(&q)).count();
            let order_inv = ok_f && steps.last().map(|s| s.size_ck == t_minus_s0).unwrap_or(true);
            runs.push(ConservationRun {
                seed_support: seed.clone(),
                strategy: strategy.to_string(),
                steps,
                order_invariance_verified: order_inv,
            });
        }
    }

    Exp003AReport {
        canonical_chain: canonical,
        s4_exact_size: s4_primes.len(),
        s4_primes,
        s4_m_log10_tau,
        conservation_runs: runs,
    }
}

fn run_exp_003_b(sieve: &Sieve) -> Exp003BReport {
    let a_limit: u64 = 150_000;
    let sqfree: Vec<u64> = (1..=a_limit)
        .filter(|&a| sieve.is_squarefree(a as usize))
        .collect();

    // Parallel exhaustive scan: for every squarefree a <= 150,000, find ALL odd witnesses p in W(a^2)
    // and check exact B_p(a) (stopping at 2 births, so we detect BOTH decreases=0 and stagnations=1!).
    let chunk_res: Vec<(u64, u64, u64, u64, u64, Vec<AbsorptionEvent>, Vec<AbsorptionEvent>)> = sqfree
        .par_iter()
        .map(|&a| {
            let fac_a = factorize_sieve(a, sieve);
            let sup: Vec<u64> = fac_a.iter().map(|&(p, _)| p).collect();
            let fac_a2: Vec<(u64, u32)> = sup.iter().map(|&p| (p, 2)).collect();
            let phi_old = totient_factorization(&fac_a2, sieve);
            let (ok, _, w_set, _) = compute_t_and_w(&sup, sieve, 200_000);
            if !ok {
                return (0, 0, 0, 0, 0, Vec::new(), Vec::new());
            }
            let f_before = w_set.len() as u64;
            let mut tested = 0u64;
            let mut comp = 0u64;
            let mut incomp = 0u64;
            let mut decs = 0u64;
            let mut stags = 0u64;
            let mut dec_ev = Vec::new();
            let mut stag_ev = Vec::new();

            for &p in &w_set {
                if p == 2 {
                    continue; // Only odd primes p in W(a^2)
                }
                tested += 1;
                let (c_ok, births, first_b) = count_new_births_when_absorbed(&phi_old, p, sieve, 500_000, 2);
                if !c_ok {
                    incomp += 1;
                    continue;
                }
                comp += 1;
                if births == 0 {
                    decs += 1;
                    if dec_ev.len() < 10 {
                        dec_ev.push(AbsorptionEvent {
                            a_support: sup.clone(),
                            absorbed_p: p,
                            f_before,
                            births: 0,
                            delta: -1,
                            first_birth: 0,
                        });
                    }
                } else if births == 1 {
                    stags += 1;
                    if stag_ev.len() < 5 {
                        stag_ev.push(AbsorptionEvent {
                            a_support: sup.clone(),
                            absorbed_p: p,
                            f_before,
                            births: 1,
                            delta: 0,
                            first_birth: first_b,
                        });
                    }
                }
            }
            (tested, comp, incomp, decs, stags, dec_ev, stag_ev)
        })
        .collect();

    let mut ex_tested = 0u64;
    let mut ex_comp = 0u64;
    let mut ex_incomp = 0u64;
    let mut ex_decs = 0u64;
    let mut ex_stags = 0u64;
    let mut ex_dec_ev = Vec::new();
    let mut ex_stag_ev = Vec::new();
    for (t, c, i, d, s, de, se) in chunk_res {
        ex_tested += t;
        ex_comp += c;
        ex_incomp += i;
        ex_decs += d;
        ex_stags += s;
        if ex_dec_ev.len() < 40 {
            ex_dec_ev.extend(de);
        }
        if ex_stag_ev.len() < 40 {
            ex_stag_ev.extend(se);
        }
    }
    ex_dec_ev.truncate(40);
    ex_stag_ev.truncate(40);

    // Adversarial family targeting zero-birth odd absorption:
    // High v_2(phi) + Fermat primes + safe primes + p = 2^k * q + 1
    let mut adv_supports: Vec<Vec<u64>> = Vec::new();
    let fermat = [3u64, 5, 17, 257, 65537];
    // 1. Primes p where p-1 = 2^a * 5^b or 2^a * 3^b or 2^a * q (minimal odd prime diversity)
    let special_primes: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .map(|p| p as u64)
        .filter(|&p| {
            if p < 5 {
                return false;
            }
            let f = factorize_sieve(p - 1, sieve);
            // Safe primes or (p-1) smooth over {2,3,5,7} or Fermat-like
            (f.len() == 1) || (f.len() == 2 && f[0].0 == 2 && f[0].1 >= 1 && f[1].1 == 1) || f.iter().all(|&(q, _)| q <= 5)
        })
        .take(3000)
        .collect();

    for &p in &special_primes {
        adv_supports.push(vec![p]);
        adv_supports.push(vec![2, p]);
    }
    // Pairs of {2,3,5}-smooth-shifted primes + Fermat primes
    let smooth25: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .map(|p| p as u64)
        .filter(|&p| p >= 5 && factorize_sieve(p - 1, sieve).iter().all(|&(q, _)| q <= 5))
        .take(250)
        .collect();
    for i in 0..smooth25.len() {
        for j in (i + 1)..smooth25.len().min(i + 80) {
            adv_supports.push(vec![smooth25[i], smooth25[j]]);
            adv_supports.push(vec![2, smooth25[i], smooth25[j]]);
        }
    }
    // Add all Fermat subsets combined with primes up to 5000
    for mask in 1..(1usize << fermat.len()) {
        let mut s = vec![2u64];
        for b in 0..fermat.len() {
            if (mask & (1 << b)) != 0 {
                s.push(fermat[b]);
            }
        }
        adv_supports.push(s);
    }

    let adv_res: Vec<(u64, u64, u64, u64, u64, Vec<AbsorptionEvent>, Vec<AbsorptionEvent>)> = adv_supports
        .par_iter()
        .map(|sup| {
            let phi_old = m_of_support(sup);
            let (ok, _, w_set, _) = compute_t_and_w(sup, sieve, 200_000);
            if !ok {
                return (0, 0, 0, 0, 0, Vec::new(), Vec::new());
            }
            let f_before = w_set.len() as u64;
            let mut tested = 0u64;
            let mut comp = 0u64;
            let mut incomp = 0u64;
            let mut decs = 0u64;
            let mut stags = 0u64;
            let mut dec_ev = Vec::new();
            let mut stag_ev = Vec::new();
            for &p in &w_set {
                if p == 2 {
                    continue;
                }
                tested += 1;
                let (c_ok, births, first_b) = count_new_births_when_absorbed(&phi_old, p, sieve, 500_000, 2);
                if !c_ok {
                    incomp += 1;
                    continue;
                }
                comp += 1;
                if births == 0 {
                    decs += 1;
                    if dec_ev.len() < 10 {
                        dec_ev.push(AbsorptionEvent {
                            a_support: sup.clone(),
                            absorbed_p: p,
                            f_before,
                            births: 0,
                            delta: -1,
                            first_birth: 0,
                        });
                    }
                } else if births == 1 {
                    stags += 1;
                    if stag_ev.len() < 5 {
                        stag_ev.push(AbsorptionEvent {
                            a_support: sup.clone(),
                            absorbed_p: p,
                            f_before,
                            births: 1,
                            delta: 0,
                            first_birth: first_b,
                        });
                    }
                }
            }
            (tested, comp, incomp, decs, stags, dec_ev, stag_ev)
        })
        .collect();

    let mut av_tested = 0u64;
    let mut av_comp = 0u64;
    let mut av_incomp = 0u64;
    let mut av_decs = 0u64;
    let mut av_stags = 0u64;
    let mut av_dec_ev = Vec::new();
    let mut av_stag_ev = Vec::new();
    for (t, c, i, d, s, de, se) in adv_res {
        av_tested += t;
        av_comp += c;
        av_incomp += i;
        av_decs += d;
        av_stags += s;
        if av_dec_ev.len() < 40 {
            av_dec_ev.extend(de);
        }
        if av_stag_ev.len() < 40 {
            av_stag_ev.extend(se);
        }
    }
    av_dec_ev.truncate(40);
    av_stag_ev.truncate(40);

    Exp003BReport {
        exhaustive_a_limit: a_limit,
        exhaustive_pairs_tested: ex_tested,
        exhaustive_complete_pairs: ex_comp,
        exhaustive_incomplete_pairs: ex_incomp,
        exhaustive_decreases_count: ex_decs,
        exhaustive_stagnations_count: ex_stags,
        exhaustive_decreases_examples: ex_dec_ev,
        exhaustive_stagnations_examples: ex_stag_ev,
        adversarial_pairs_tested: av_tested,
        adversarial_complete_pairs: av_comp,
        adversarial_incomplete_pairs: av_incomp,
        adversarial_decreases_count: av_decs,
        adversarial_stagnations_count: av_stags,
        adversarial_decreases_examples: av_dec_ev,
        adversarial_stagnations_examples: av_stag_ev,
    }
}

fn run_exp_003_c(sieve: &Sieve) -> Exp003CReport {
    // 1. Safe-prime triples a = 2 * p1 * p2 for safe primes p1 < p2 < 50,000 (a up to ~2.5e9, n up to ~6e18)
    let safe_p: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .filter(|&p| p >= 5 && p < 50_000 && sieve.is_prime_fast(((p - 1) / 2) as u64))
        .map(|p| p as u64)
        .collect();

    let mut pairs: Vec<(u64, u64)> = Vec::new();
    for i in 0..safe_p.len() {
        for j in (i + 1)..safe_p.len() {
            pairs.push((safe_p[i], safe_p[j]));
        }
    }
    let triple_res: Vec<(bool, u64, Vec<u64>)> = pairs
        .par_iter()
        .map(|&(p1, p2)| {
            let sup = vec![2, p1, p2];
            let (ok, _, w, _) = compute_t_and_w(&sup, sieve, 200_000);
            (ok, w.len() as u64, sup)
        })
        .collect();

    let mut sp_comp = 0u64;
    let mut sp_min_f = u64::MAX;
    let mut sp_f2 = 0u64;
    let mut sp_f1 = Vec::new();
    for (ok, f, sup) in triple_res {
        if ok {
            sp_comp += 1;
            if f < sp_min_f {
                sp_min_f = f;
            }
            if f == 2 {
                sp_f2 += 1;
            }
            if f <= 1 {
                sp_f1.push(sup);
            }
        }
    }

    // 2. All a = 2 * p for odd primes p < 1,000,000 (78,497 primes)
    let odd_p: Vec<u64> = sieve
        .primes
        .iter()
        .copied()
        .filter(|&p| p >= 3 && p < 1_000_000)
        .map(|p| p as u64)
        .collect();
    let two_p_f1: Vec<u64> = odd_p
        .par_iter()
        .filter_map(|&p| {
            let sup = vec![2, p];
            let (ok, _, w, _) = compute_t_and_w(&sup, sieve, 200_000);
            if ok && w.len() <= 1 {
                Some(p)
            } else {
                None
            }
        })
        .collect();

    // 3. All non-empty subsets of {2, 3, 5, 17, 257, 65537}
    let fermat_all = [2u64, 3, 5, 17, 257, 65537];
    let mut fermat_res = Vec::new();
    for mask in 1..(1usize << fermat_all.len()) {
        let mut sup = Vec::new();
        for b in 0..fermat_all.len() {
            if (mask & (1 << b)) != 0 {
                sup.push(fermat_all[b]);
            }
        }
        let (ok, _, w, _) = compute_t_and_w(&sup, sieve, 1_000_000);
        fermat_res.push((sup, ok, w.len() as u64, *w.first().unwrap_or(&0)));
    }

    // 4. Primorials p_k# for k = 1..=12
    let mut prim_res = Vec::new();
    for k in 1..=12 {
        let sup: Vec<u64> = sieve.primes[..k].iter().map(|&p| p as u64).collect();
        let m_fac = m_of_support(&sup);
        let tau = tau_from_factors(&m_fac);
        let (ok, _, w, _) = compute_t_and_w(&sup, sieve, 2_000_000);
        prim_res.push((k, ok, w.len() as u64, *w.first().unwrap_or(&0), tau.to_string()));
    }

    Exp003CReport {
        safe_prime_triples_tested: pairs.len() as u64,
        safe_prime_triples_complete: sp_comp,
        safe_prime_triples_f1: sp_f1,
        safe_prime_triples_min_f: sp_min_f,
        safe_prime_triples_f2_count: sp_f2,
        two_times_prime_limit: 1_000_000,
        two_times_prime_tested: odd_p.len() as u64,
        two_times_prime_f1: two_p_f1,
        fermat_subsets_tested: fermat_res.len(),
        fermat_subsets_results: fermat_res,
        primorials_results: prim_res,
    }
}

fn main() {
    let t0 = Instant::now();
    let sieve = Sieve::new(1_100_000);

    eprintln!("Running EXP-003-A (canonical chains & M. H. Alberto's R_k / C_k)...");
    let a_rep = run_exp_003_a(&sieve);
    eprintln!(
        "  Done EXP-003-A: |S_4| = {}, log10(tau(M(S_4))) = {:.2}",
        a_rep.s4_exact_size, a_rep.s4_m_log10_tau
    );

    eprintln!("Running EXP-003-B (exhaustive + adversarial odd-prime absorption search)...");
    let b_rep = run_exp_003_b(&sieve);
    eprintln!(
        "  Done EXP-003-B: exhaustive tested={} complete={} decreases={} stagnations={}; adversarial tested={} complete={} decreases={} stagnations={}",
        b_rep.exhaustive_pairs_tested,
        b_rep.exhaustive_complete_pairs,
        b_rep.exhaustive_decreases_count,
        b_rep.exhaustive_stagnations_count,
        b_rep.adversarial_pairs_tested,
        b_rep.adversarial_complete_pairs,
        b_rep.adversarial_decreases_count,
        b_rep.adversarial_stagnations_count,
    );

    eprintln!("Running EXP-003-C (targeted F(a^2) = 1 search)...");
    let c_rep = run_exp_003_c(&sieve);
    eprintln!(
        "  Done EXP-003-C: safe triples tested={} complete={} min_F={} f2_count={} f1_count={}; 2*p tested={} f1_count={}",
        c_rep.safe_prime_triples_tested,
        c_rep.safe_prime_triples_complete,
        c_rep.safe_prime_triples_min_f,
        c_rep.safe_prime_triples_f2_count,
        c_rep.safe_prime_triples_f1.len(),
        c_rep.two_times_prime_tested,
        c_rep.two_times_prime_f1.len(),
    );

    let full = Exp003FullReport {
        elapsed_seconds: t0.elapsed().as_secs_f64(),
        exp_003_a: a_rep,
        exp_003_b: b_rep,
        exp_003_c: c_rep,
    };

    let out_path = PathBuf::from(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML\reports\exp003_abc_rust.json");
    if let Some(p) = out_path.parent() {
        fs::create_dir_all(p).unwrap();
    }
    fs::write(&out_path, serde_json::to_string_pretty(&full).unwrap()).unwrap();
    eprintln!("Saved {} in {:.2}s", out_path.display(), full.elapsed_seconds);
}
