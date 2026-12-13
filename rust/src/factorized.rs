use std::collections::BTreeMap;
use serde::{Deserialize, Serialize};

use crate::arithmetic::factorize_u64;

/// Compact symbolic prime-power factorization prod_{p} p^{e_p}.
/// Avoids expanding astronomically large integers.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct FactoredInt {
    pub factors: BTreeMap<u64, u64>,
}

impl FactoredInt {
    pub fn one() -> Self {
        Self {
            factors: BTreeMap::new(),
        }
    }

    pub fn from_u64(n: u64) -> Self {
        assert!(n > 0, "FactoredInt requires n > 0");
        let mut map = BTreeMap::new();
        for (p, e) in factorize_u64(n) {
            map.insert(p, e as u64);
        }
        Self { factors: map }
    }

    pub fn from_map(factors: BTreeMap<u64, u64>) -> Self {
        let cleaned = factors.into_iter().filter(|&(_, e)| e > 0).collect();
        Self { factors: cleaned }
    }

    pub fn valuation(&self, p: u64) -> u64 {
        *self.factors.get(&p).unwrap_or(&0)
    }

    pub fn multiply(&self, other: &Self) -> Self {
        let mut acc = self.factors.clone();
        for (&p, &e) in &other.factors {
            *acc.entry(p).or_insert(0) += e;
        }
        Self { factors: acc }
    }

    /// Compute exact symbolic prime factorization of Euler's totient phi(self)
    /// without ever expanding the integer.
    pub fn totient_factored(&self) -> Self {
        let mut acc: BTreeMap<u64, u64> = BTreeMap::new();
        for (&p, &e) in &self.factors {
            if e > 1 {
                *acc.entry(p).or_insert(0) += e - 1;
            }
            for (q, qe) in factorize_u64(p - 1) {
                *acc.entry(q).or_insert(0) += qe as u64;
            }
        }
        Self { factors: acc }
    }

    pub fn same_totient(&self, other: &Self) -> bool {
        self.totient_factored() == other.totient_factored()
    }

    pub fn log10_approx(&self) -> f64 {
        self.factors
            .iter()
            .map(|(&p, &e)| (e as f64) * (p as f64).log10())
            .sum()
    }
}
