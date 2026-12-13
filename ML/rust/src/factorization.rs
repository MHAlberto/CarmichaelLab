//! Exact factorization helpers using precomputed SPF sieve and `carmichaellab_rs`.
use std::collections::BTreeMap;

use carmichaellab_rs::arithmetic::factorize_u64;
use crate::arithmetic::Sieve;

/// Factorize `n <= sieve.limit` into sorted `(prime, exponent)` pairs.
pub fn factorize_sieve(n: u64, sieve: &Sieve) -> Vec<(u64, u32)> {
    debug_assert!(n >= 1);
    let mut out = Vec::new();
    if n == 1 {
        return out;
    }
    if (n as usize) <= sieve.limit {
        let mut cur = n as usize;
        while cur > 1 {
            let p = sieve.spf[cur] as usize;
            let mut e = 0u32;
            while cur % p == 0 {
                cur /= p;
                e += 1;
            }
            out.push((p as u64, e));
        }
        return out;
    }
    // Fallback to exact Pollard-rho + deterministic MR from carmichaellab-rs
    factorize_u64(n)
}

/// Merge prime factors of `val` into `acc` map.
pub fn add_factors_into(val: u64, sieve: &Sieve, acc: &mut BTreeMap<u64, u32>) {
    for (p, e) in factorize_sieve(val, sieve) {
        *acc.entry(p).or_insert(0) += e;
    }
}
