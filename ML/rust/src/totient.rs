//! Exact totient factorization and arithmetic functions from prime factorizations.
use std::collections::BTreeMap;

use num_bigint::BigUint;
use num_traits::One;

use crate::arithmetic::Sieve;
use crate::factorization::add_factors_into;

/// Given prime factorization of `n`, compute the exact prime factorization of `phi(n)`.
/// Uses: phi(prod p^e) = prod p^(e-1) * (p - 1).
pub fn totient_factorization(n_factors: &[(u64, u32)], sieve: &Sieve) -> Vec<(u64, u32)> {
    let mut acc: BTreeMap<u64, u32> = BTreeMap::new();
    for &(p, e) in n_factors {
        if e > 1 {
            *acc.entry(p).or_insert(0) += e - 1;
        }
        if p > 2 {
            add_factors_into(p - 1, sieve, &mut acc);
        }
    }
    acc.into_iter().collect()
}

/// Exact product of prime powers as BigUint (lossless for arbitrarily large integers).
pub fn eval_biguint(factors: &[(u64, u32)]) -> BigUint {
    let mut res = BigUint::one();
    for &(p, e) in factors {
        res *= BigUint::from(p).pow(e);
    }
    res
}

/// Exact divisor count tau(n) = prod (e + 1) as u128 (saturating only if absurdly huge).
pub fn tau_from_factors(factors: &[(u64, u32)]) -> u128 {
    let mut acc: u128 = 1;
    for &(_, e) in factors {
        acc = acc.saturating_mul((e as u128) + 1);
    }
    acc
}

/// Exact sum of divisors sigma(n) = prod (p^(e+1) - 1)/(p - 1) as BigUint.
pub fn sigma_from_factors(factors: &[(u64, u32)]) -> BigUint {
    let mut acc = BigUint::one();
    for &(p, e) in factors {
        let bp = BigUint::from(p);
        let num = bp.pow(e + 1) - 1u32;
        let den = BigUint::from(p - 1);
        acc *= num / den;
    }
    acc
}

/// Natural log approximation from prime factorization (never used for exact identities).
pub fn log_from_factors(factors: &[(u64, u32)]) -> f64 {
    factors
        .iter()
        .map(|&(p, e)| (e as f64) * (p as f64).ln())
        .sum()
}

/// Exact totient ratio phi(n)/n = prod (1 - 1/p) in f64 for ML feature use.
pub fn totient_ratio_from_factors(factors: &[(u64, u32)]) -> f64 {
    let mut r = 1.0f64;
    for &(p, _) in factors {
        r *= (p as f64 - 1.0) / (p as f64);
    }
    r
}
