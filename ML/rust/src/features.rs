//! Feature vector construction matching Section 5 of PomeranceML specification.
use crate::arithmetic::Sieve;
use crate::pomerance::compute_pomerance_obstructions;
use crate::totient::{
    eval_biguint, log_from_factors, sigma_from_factors, tau_from_factors, totient_factorization,
    totient_ratio_from_factors,
};

#[derive(Debug, Clone)]
pub struct FeatureRow {
    pub dataset_tag: String,
    pub family: String,
    pub n_str: String,
    pub a_str: String,
    pub log_n: f64,
    pub phi_str: String,
    pub radical_str: String,
    pub tail_factor_str: String,
    pub omega: u32,
    pub big_omega: u32,
    pub tau: u128,
    pub sigma_str: String,
    pub phi_tau: u128,
    pub phi_omega: u32,
    pub smallest_prime: u64,
    pub largest_prime: u64,
    pub min_exponent: u32,
    pub max_exponent: u32,
    pub v2: u32,
    pub v3: u32,
    pub v5: u32,
    pub v7: u32,
    pub totient_ratio: f64,
    pub is_squarefree: u8,
    pub is_powerful: u8,
    pub prime_prefix_length: u32,
    pub first_missing_prime: u64,
    pub failure_count: u64,
    pub first_failure_prime: u64,
    pub last_failure_prime: u64,
    pub external_failure_count: u64,
    pub internal_failure_count: u64,
    pub candidate_prime_count: u64,
    pub failure_density: f64,
    pub satisfies_pomerance: u8,
    pub computation_complete: u8,
    pub support_str: String,
    pub witnesses_str: String,
}

pub const CSV_HEADER: &str = "dataset,family,n,a,log_n,phi,radical,tail_factor,omega,big_omega,tau,sigma,phi_tau,phi_omega,smallest_prime,largest_prime,min_exponent,max_exponent,v2,v3,v5,v7,totient_ratio,is_squarefree,is_powerful,prime_prefix_length,first_missing_prime,failure_count,first_failure_prime,last_failure_prime,external_failure_count,internal_failure_count,candidate_prime_count,failure_density,satisfies_pomerance,computation_complete,support,witnesses";

impl FeatureRow {
    pub fn to_csv_line(&self) -> String {
        format!(
            "{},{},{},{},{:.8},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{:.8},{},{},{},{},{},{},{},{},{},{},{:.8},{},{},{},{}",
            self.dataset_tag,
            self.family,
            self.n_str,
            self.a_str,
            self.log_n,
            self.phi_str,
            self.radical_str,
            self.tail_factor_str,
            self.omega,
            self.big_omega,
            self.tau,
            self.sigma_str,
            self.phi_tau,
            self.phi_omega,
            self.smallest_prime,
            self.largest_prime,
            self.min_exponent,
            self.max_exponent,
            self.v2,
            self.v3,
            self.v5,
            self.v7,
            self.totient_ratio,
            self.is_squarefree,
            self.is_powerful,
            self.prime_prefix_length,
            self.first_missing_prime,
            self.failure_count,
            self.first_failure_prime,
            self.last_failure_prime,
            self.external_failure_count,
            self.internal_failure_count,
            self.candidate_prime_count,
            self.failure_density,
            self.satisfies_pomerance,
            self.computation_complete,
            self.support_str,
            self.witnesses_str,
        )
    }
}

fn val_of(factors: &[(u64, u32)], p: u64) -> u32 {
    match factors.binary_search_by_key(&p, |&(q, _)| q) {
        Ok(i) => factors[i].1,
        Err(_) => 0,
    }
}

/// Build complete feature + target row from exact prime factorization of `n`.
pub fn build_feature_row(
    dataset_tag: &str,
    family: &str,
    n_factors: &[(u64, u32)],
    a_str: String,
    sieve: &Sieve,
    max_divisors: u128,
    collect_witnesses: bool,
) -> FeatureRow {
    let phi_factors = totient_factorization(n_factors, sieve);
    let n_big = eval_biguint(n_factors);
    let phi_big = eval_biguint(&phi_factors);
    let rad_factors: Vec<(u64, u32)> = n_factors.iter().map(|&(p, _)| (p, 1)).collect();
    let rad_big = eval_biguint(&rad_factors);
    let tail_big = &n_big / &rad_big;
    let sigma_big = sigma_from_factors(n_factors);

    let omega = n_factors.len() as u32;
    let big_omega: u32 = n_factors.iter().map(|&(_, e)| e).sum();
    let tau = tau_from_factors(n_factors);
    let phi_tau = tau_from_factors(&phi_factors);
    let phi_omega = phi_factors.len() as u32;

    let smallest_prime = n_factors.first().map(|&(p, _)| p).unwrap_or(0);
    let largest_prime = n_factors.last().map(|&(p, _)| p).unwrap_or(0);
    let min_exponent = n_factors.iter().map(|&(_, e)| e).min().unwrap_or(0);
    let max_exponent = n_factors.iter().map(|&(_, e)| e).max().unwrap_or(0);

    let v2 = val_of(n_factors, 2);
    let v3 = val_of(n_factors, 3);
    let v5 = val_of(n_factors, 5);
    let v7 = val_of(n_factors, 7);

    let is_squarefree = if n_factors.iter().all(|&(_, e)| e == 1) { 1 } else { 0 };
    let is_powerful = if !n_factors.is_empty() && n_factors.iter().all(|&(_, e)| e >= 2) {
        1
    } else {
        0
    };

    // prime_prefix_length: length of initial segment of primes whose SQUARES divide n
    let mut prime_prefix_length = 0u32;
    for &p32 in &sieve.primes {
        if val_of(n_factors, p32 as u64) >= 2 {
            prime_prefix_length += 1;
        } else {
            break;
        }
    }

    // first_missing_prime: smallest prime that does NOT divide n
    let mut first_missing_prime = 2u64;
    for &p32 in &sieve.primes {
        if val_of(n_factors, p32 as u64) == 0 {
            first_missing_prime = p32 as u64;
            break;
        }
    }

    let pom = compute_pomerance_obstructions(
        n_factors,
        &phi_factors,
        sieve,
        max_divisors,
        collect_witnesses,
    );

    let support_str = if collect_witnesses {
        n_factors
            .iter()
            .map(|&(p, e)| if e == 1 { format!("{p}") } else { format!("{p}^{e}") })
            .collect::<Vec<_>>()
            .join("*")
    } else {
        String::new()
    };
    let witnesses_str = if collect_witnesses {
        pom.witnesses
            .iter()
            .map(|p| p.to_string())
            .collect::<Vec<_>>()
            .join(";")
    } else {
        String::new()
    };

    FeatureRow {
        dataset_tag: dataset_tag.to_string(),
        family: family.to_string(),
        n_str: n_big.to_string(),
        a_str,
        log_n: log_from_factors(n_factors),
        phi_str: phi_big.to_string(),
        radical_str: rad_big.to_string(),
        tail_factor_str: tail_big.to_string(),
        omega,
        big_omega,
        tau,
        sigma_str: sigma_big.to_string(),
        phi_tau,
        phi_omega,
        smallest_prime,
        largest_prime,
        min_exponent,
        max_exponent,
        v2,
        v3,
        v5,
        v7,
        totient_ratio: totient_ratio_from_factors(n_factors),
        is_squarefree,
        is_powerful,
        prime_prefix_length,
        first_missing_prime,
        failure_count: pom.failure_count,
        first_failure_prime: pom.first_failure_prime,
        last_failure_prime: pom.last_failure_prime,
        external_failure_count: pom.external_failure_count,
        internal_failure_count: pom.internal_failure_count,
        candidate_prime_count: pom.candidate_prime_count,
        failure_density: pom.failure_density,
        satisfies_pomerance: if pom.satisfies_pomerance { 1 } else { 0 },
        computation_complete: if pom.computation_complete { 1 } else { 0 },
        support_str,
        witnesses_str,
    }
}
