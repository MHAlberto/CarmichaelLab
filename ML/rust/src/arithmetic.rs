//! Sieve, prime lookup, and deterministic primality helpers reusing `carmichaellab_rs`.
use carmichaellab_rs::primality::is_prime_deterministic_u64;

/// Precomputed Smallest Prime Factor (SPF) sieve + prime bitset up to `limit`.
pub struct Sieve {
    pub limit: usize,
    pub spf: Vec<u32>,
    pub primes: Vec<u32>,
}

impl Sieve {
    pub fn new(limit: usize) -> Self {
        let mut spf = vec![0u32; limit + 1];
        let mut primes = Vec::new();
        for i in 2..=limit {
            if spf[i] == 0 {
                spf[i] = i as u32;
                primes.push(i as u32);
            }
            for &p in &primes {
                let prod = i * (p as usize);
                if prod > limit || p > spf[i] {
                    break;
                }
                spf[prod] = p;
            }
        }
        Self { limit, spf, primes }
    }

    #[inline]
    pub fn is_prime_fast(&self, n: u64) -> bool {
        if n < 2 {
            return false;
        }
        if (n as usize) <= self.limit {
            return self.spf[n as usize] as u64 == n;
        }
        is_prime_deterministic_u64(n)
    }

    #[inline]
    pub fn is_squarefree(&self, mut n: usize) -> bool {
        if n == 0 {
            return false;
        }
        while n > 1 {
            let p = self.spf[n] as usize;
            n /= p;
            if n % p == 0 {
                return false;
            }
        }
        true
    }
}
