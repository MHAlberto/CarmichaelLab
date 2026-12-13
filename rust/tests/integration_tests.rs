use std::collections::BTreeMap;
use num_bigint::BigUint;
use std::str::FromStr;

use carmichaellab_rs::arithmetic::{batch_totient_u64, divisors_u64, euler_totient_u64, factorize_u64};
use carmichaellab_rs::factorized::FactoredInt;
use carmichaellab_rs::primality::{
    classify_primality_big, is_prime_deterministic_u64, verify_pratt_certificate, PrattCertificate,
    PrimalityResult,
};

#[test]
fn test_totient_and_factorization() {
    assert_eq!(euler_totient_u64(1), 1);
    assert_eq!(euler_totient_u64(36), 12);
    assert_eq!(euler_totient_u64(999_983), 999_982);
    assert_eq!(factorize_u64(360), vec![(2, 3), (3, 2), (5, 1)]);
    assert_eq!(divisors_u64(12), vec![1, 2, 3, 4, 6, 12]);
}

#[test]
fn test_primality_and_certificate() {
    assert!(is_prime_deterministic_u64(2));
    assert!(is_prime_deterministic_u64(1_000_000_007));
    assert!(!is_prime_deterministic_u64(561)); // Carmichael number, composite!
    let cert = PrattCertificate {
        prime: 43,
        witness: 3,
        factors_of_p_minus_1: vec![2, 3, 7],
    };
    assert!(verify_pratt_certificate(&cert));

    let big_p = BigUint::from_str("170141183460469231731687303715884105727").unwrap(); // 2^127 - 1
    match classify_primality_big(&big_p) {
        PrimalityResult::ProbablePrime { .. } => {}
        other => panic!("Expected ProbablePrime for M_127, got {other:?}"),
    }
}

#[test]
fn test_symbolic_factored_totient() {
    let mut m = BTreeMap::new();
    m.insert(2u64, 1_000_000u64);
    m.insert(3u64, 500_000u64);
    let f = FactoredInt::from_map(m);
    let phi = f.totient_factored();
    assert_eq!(phi.valuation(2), 1_000_000);
    assert_eq!(phi.valuation(3), 499_999);
    assert!(f.log10_approx() > 500_000.0);
}

#[test]
fn test_parallel_batch_totient() {
    let vals: Vec<u64> = (1..=200).collect();
    let res = batch_totient_u64(&vals);
    assert_eq!(res.len(), 200);
    assert_eq!(res[35], (36, 12));
}
