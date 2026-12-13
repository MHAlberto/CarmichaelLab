//! Exact computation of Pomerance obstruction set W(n) = {p prime : (p-1) | phi(n), p^2 nmid n}.
use crate::arithmetic::Sieve;
use crate::totient::tau_from_factors;

#[derive(Debug, Clone)]
pub struct PomeranceStats {
    pub failure_count: u64,
    pub first_failure_prime: u64,
    pub last_failure_prime: u64,
    pub external_failure_count: u64,
    pub internal_failure_count: u64,
    pub candidate_prime_count: u64,
    pub failure_density: f64,
    pub satisfies_pomerance: bool,
    pub computation_complete: bool,
    pub witnesses: Vec<u64>,
}

/// Look up valuation v_p(n) in sorted `n_factors`.
#[inline]
fn val_in_sorted(n_factors: &[(u64, u32)], p: u64) -> u32 {
    match n_factors.binary_search_by_key(&p, |&(q, _)| q) {
        Ok(idx) => n_factors[idx].1,
        Err(_) => 0,
    }
}

/// Compute exact Pomerance obstruction set W(n) from factorizations of `n` and `phi(n)`.
/// If `tau(phi(n)) > max_divisors` or any divisor exceeds `u64::MAX - 1`, marks `computation_complete = false`
/// without falsely claiming completeness.
pub fn compute_pomerance_obstructions(
    n_factors: &[(u64, u32)],
    phi_factors: &[(u64, u32)],
    sieve: &Sieve,
    max_divisors: u128,
    collect_witnesses: bool,
) -> PomeranceStats {
    let phi_tau = tau_from_factors(phi_factors);
    if phi_tau > max_divisors {
        return PomeranceStats {
            failure_count: 0,
            first_failure_prime: 0,
            last_failure_prime: 0,
            external_failure_count: 0,
            internal_failure_count: 0,
            candidate_prime_count: 0,
            failure_density: 0.0,
            satisfies_pomerance: false,
            computation_complete: false,
            witnesses: Vec::new(),
        };
    }

    // Generate all divisors d | phi(n) via DFS without allocating giant Vecs.
    let mut candidate_prime_count: u64 = 0;
    let mut failure_count: u64 = 0;
    let mut external_failure_count: u64 = 0;
    let mut internal_failure_count: u64 = 0;
    let mut first_failure_prime: u64 = 0;
    let mut last_failure_prime: u64 = 0;
    let mut overflowed = false;
    let mut witnesses = Vec::new();

    #[allow(clippy::too_many_arguments)]
    fn dfs(
        idx: usize,
        cur: u128,
        phi_factors: &[(u64, u32)],
        n_factors: &[(u64, u32)],
        sieve: &Sieve,
        collect_witnesses: bool,
        candidate_prime_count: &mut u64,
        failure_count: &mut u64,
        external_failure_count: &mut u64,
        internal_failure_count: &mut u64,
        first_failure_prime: &mut u64,
        last_failure_prime: &mut u64,
        overflowed: &mut bool,
        witnesses: &mut Vec<u64>,
    ) {
        if *overflowed {
            return;
        }
        if idx == phi_factors.len() {
            if cur >= u64::MAX as u128 {
                *overflowed = true;
                return;
            }
            let p = (cur as u64) + 1;
            if sieve.is_prime_fast(p) {
                *candidate_prime_count += 1;
                let vp = val_in_sorted(n_factors, p);
                if vp < 2 {
                    *failure_count += 1;
                    if vp == 0 {
                        *external_failure_count += 1;
                    } else {
                        *internal_failure_count += 1;
                    }
                    if *first_failure_prime == 0 || p < *first_failure_prime {
                        *first_failure_prime = p;
                    }
                    if p > *last_failure_prime {
                        *last_failure_prime = p;
                    }
                    if collect_witnesses && witnesses.len() < 64 {
                        witnesses.push(p);
                    }
                }
            }
            return;
        }
        let (q, e) = phi_factors[idx];
        let mut mul: u128 = cur;
        for step in 0..=e {
            dfs(
                idx + 1,
                mul,
                phi_factors,
                n_factors,
                sieve,
                collect_witnesses,
                candidate_prime_count,
                failure_count,
                external_failure_count,
                internal_failure_count,
                first_failure_prime,
                last_failure_prime,
                overflowed,
                witnesses,
            );
            if step < e {
                match mul.checked_mul(q as u128) {
                    Some(v) => mul = v,
                    None => {
                        *overflowed = true;
                        return;
                    }
                }
            }
        }
    }

    dfs(
        0,
        1,
        phi_factors,
        n_factors,
        sieve,
        collect_witnesses,
        &mut candidate_prime_count,
        &mut failure_count,
        &mut external_failure_count,
        &mut internal_failure_count,
        &mut first_failure_prime,
        &mut last_failure_prime,
        &mut overflowed,
        &mut witnesses,
    );

    if overflowed {
        return PomeranceStats {
            failure_count: 0,
            first_failure_prime: 0,
            last_failure_prime: 0,
            external_failure_count: 0,
            internal_failure_count: 0,
            candidate_prime_count: 0,
            failure_density: 0.0,
            satisfies_pomerance: false,
            computation_complete: false,
            witnesses: Vec::new(),
        };
    }

    if collect_witnesses {
        witnesses.sort_unstable();
    }
    let failure_density = if candidate_prime_count > 0 {
        (failure_count as f64) / (candidate_prime_count as f64)
    } else {
        0.0
    };

    PomeranceStats {
        failure_count,
        first_failure_prime,
        last_failure_prime,
        external_failure_count,
        internal_failure_count,
        candidate_prime_count,
        failure_density,
        satisfies_pomerance: failure_count == 0,
        computation_complete: true,
        witnesses,
    }
}
