use num_bigint::BigUint;
use num_traits::{One, Zero};
use serde::{Deserialize, Serialize};

/// Explicitly distinguishes deterministic primality proofs from probabilistic tests.
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
#[serde(tag = "kind", rename_all = "snake_case")]
pub enum PrimalityResult {
    Composite,
    DeterministicPrime { method: String },
    ProbablePrime { rounds: usize, method: String },
}

/// Verifiable Lucas/Pratt-style certificate node (p is prime if a^(p-1)=1 mod p and
/// for every prime q | (p-1), a^((p-1)/q) != 1 mod p).
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PrattCertificate {
    pub prime: u64,
    pub witness: u64,
    pub factors_of_p_minus_1: Vec<u64>,
}

pub fn mod_pow_u64(base: u64, mut exp: u64, modulus: u64) -> u64 {
    if modulus == 1 {
        return 0;
    }
    let mut result: u128 = 1;
    let mut b: u128 = (base % modulus) as u128;
    let m: u128 = modulus as u128;
    while exp > 0 {
        if (exp & 1) == 1 {
            result = (result * b) % m;
        }
        b = (b * b) % m;
        exp >>= 1;
    }
    result as u64
}

/// Deterministic Miller-Rabin primality test valid for all u64 (n < 2^64).
/// Bases from Sinclair (2011) / Sorenson & Webster (2015).
pub fn is_prime_deterministic_u64(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    const SMALL: [u64; 12] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
    for &p in &SMALL {
        if n == p {
            return true;
        }
        if n % p == 0 {
            return false;
        }
    }
    let mut d = n - 1;
    let mut s = 0u32;
    while (d & 1) == 0 {
        d >>= 1;
        s += 1;
    }
    const BASES: [u64; 7] = [2, 325, 9375, 28178, 450775, 9780504, 1795265022];
    'witness: for &a in &BASES {
        if a % n == 0 {
            continue;
        }
        let mut x = mod_pow_u64(a, d, n);
        if x == 1 || x == n - 1 {
            continue;
        }
        for _ in 1..s {
            x = ((x as u128 * x as u128) % n as u128) as u64;
            if x == n - 1 {
                continue 'witness;
            }
        }
        return false;
    }
    true
}

/// Verify a Pratt primality certificate for a u64 candidate (assuming prime factors of p-1).
pub fn verify_pratt_certificate(cert: &PrattCertificate) -> bool {
    let p = cert.prime;
    if p == 2 {
        return true;
    }
    if p < 2 || p % 2 == 0 {
        return false;
    }
    if mod_pow_u64(cert.witness, p - 1, p) != 1 {
        return false;
    }
    let mut rem = p - 1;
    for &q in &cert.factors_of_p_minus_1 {
        if !is_prime_deterministic_u64(q) || (p - 1) % q != 0 {
            return false;
        }
        if mod_pow_u64(cert.witness, (p - 1) / q, p) == 1 {
            return false;
        }
        while rem % q == 0 {
            rem /= q;
        }
    }
    rem == 1
}

/// Probabilistic Miller-Rabin primality test for arbitrary-precision BigUint.
pub fn classify_primality_big(n: &BigUint) -> PrimalityResult {
    if let Ok(v) = u64::try_from(n) {
        if is_prime_deterministic_u64(v) {
            return PrimalityResult::DeterministicPrime {
                method: "deterministic_miller_rabin_u64".to_string(),
            };
        } else {
            return PrimalityResult::Composite;
        }
    }
    let two = BigUint::from(2u32);
    if n < &two {
        return PrimalityResult::Composite;
    }
    let small_primes: [u64; 15] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47];
    for &sp in &small_primes {
        let bp = BigUint::from(sp);
        if n == &bp {
            return PrimalityResult::DeterministicPrime {
                method: "small_prime".to_string(),
            };
        }
        if (n % &bp).is_zero() {
            return PrimalityResult::Composite;
        }
    }
    let one = BigUint::one();
    let n_minus_1 = n - &one;
    let mut d = n_minus_1.clone();
    let mut s = 0usize;
    while (&d & &one).is_zero() {
        d >>= 1;
        s += 1;
    }
    let bases: [u64; 12] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
    'outer: for &a in &bases {
        let ba = BigUint::from(a);
        let mut x = ba.modpow(&d, n);
        if x == one || x == n_minus_1 {
            continue;
        }
        for _ in 1..s {
            x = (&x * &x) % n;
            if x == n_minus_1 {
                continue 'outer;
            }
        }
        return PrimalityResult::Composite;
    }
    PrimalityResult::ProbablePrime {
        rounds: bases.len(),
        method: "miller_rabin_12_fixed_bases".to_string(),
    }
}
