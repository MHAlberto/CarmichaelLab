use std::fs;
use std::path::Path;

use num_bigint::BigUint;
use num_integer::Integer;
use rayon::prelude::*;
use serde::{Deserialize, Serialize};

use crate::primality::is_prime_deterministic_u64;

fn mul_mod_u64(a: u64, b: u64, m: u64) -> u64 {
    ((a as u128 * b as u128) % m as u128) as u64
}

fn pollard_rho_u64(n: u64) -> u64 {
    if n % 2 == 0 {
        return 2;
    }
    let mut c: u64 = 1;
    loop {
        let mut x: u64 = 2;
        let mut y: u64 = 2;
        let mut d: u64 = 1;
        let f = |v: u64, c: u64| (mul_mod_u64(v, v, n) + c) % n;
        while d == 1 {
            x = f(x, c);
            y = f(f(y, c), c);
            let diff = x.abs_diff(y);
            d = diff.gcd(&n);
        }
        if d != n {
            return d;
        }
        c += 1;
    }
}

fn factor_rec_u64(n: u64, out: &mut Vec<u64>) {
    if n == 1 {
        return;
    }
    if is_prime_deterministic_u64(n) {
        out.push(n);
        return;
    }
    let d = pollard_rho_u64(n);
    factor_rec_u64(d, out);
    factor_rec_u64(n / d, out);
}

/// Exact prime factorization of a positive u64 as sorted (prime, exponent) pairs.
pub fn factorize_u64(mut n: u64) -> Vec<(u64, u32)> {
    assert!(n > 0, "n must be positive");
    let mut primes = Vec::new();
    for p in [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] {
        while n % p == 0 {
            primes.push(p);
            n /= p;
        }
    }
    if n > 1 {
        factor_rec_u64(n, &mut primes);
    }
    primes.sort_unstable();
    let mut result: Vec<(u64, u32)> = Vec::new();
    for p in primes {
        if let Some(last) = result.last_mut() {
            if last.0 == p {
                last.1 += 1;
                continue;
            }
        }
        result.push((p, 1));
    }
    result
}

/// Exact Euler totient phi(n) for positive u64.
pub fn euler_totient_u64(n: u64) -> u64 {
    assert!(n > 0, "n must be positive");
    let mut res = n;
    for (p, _) in factorize_u64(n) {
        res = (res / p) * (p - 1);
    }
    res
}

/// Exact sorted list of all positive divisors of n.
pub fn divisors_u64(n: u64) -> Vec<u64> {
    assert!(n > 0, "n must be positive");
    let mut divs = vec![1u64];
    for (p, e) in factorize_u64(n) {
        let mut next = Vec::with_capacity(divs.len() * (e as usize + 1));
        let mut pe = 1u64;
        for _ in 0..=e {
            for &d in &divs {
                next.push(d * pe);
            }
            pe = pe.saturating_mul(p);
        }
        divs = next;
    }
    divs.sort_unstable();
    divs
}

/// Exact modular exponentiation on arbitrary-precision BigUint.
pub fn mod_pow_big(base: &BigUint, exp: &BigUint, modulus: &BigUint) -> BigUint {
    base.modpow(exp, modulus)
}

/// Parallel batch computation of Euler totient using Rayon.
pub fn batch_totient_u64(inputs: &[u64]) -> Vec<(u64, u64)> {
    inputs
        .par_iter()
        .map(|&n| (n, euler_totient_u64(n)))
        .collect()
}

/// Simple JSON checkpoint helper for resumable experiments.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Checkpoint<T> {
    pub label: String,
    pub state: T,
}

pub fn save_checkpoint<T: Serialize>(path: &Path, ckpt: &Checkpoint<T>) -> std::io::Result<()> {
    let data = serde_json::to_string_pretty(ckpt).expect("serialize checkpoint");
    let tmp = path.with_extension("tmp");
    fs::write(&tmp, data)?;
    fs::rename(&tmp, path)
}

pub fn load_checkpoint<T: for<'de> Deserialize<'de>>(path: &Path) -> std::io::Result<Checkpoint<T>> {
    let data = fs::read_to_string(path)?;
    let ckpt = serde_json::from_str(&data).expect("deserialize checkpoint");
    Ok(ckpt)
}
