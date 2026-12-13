use pomeranceml_gen::arithmetic::Sieve;
use pomeranceml_gen::factorization::factorize_sieve;
use pomeranceml_gen::features::build_feature_row;

#[test]
fn test_small_pomerance_obstructions() {
    let sieve = Sieve::new(10_000);

    // n = 1: phi(1)=1, divisors={1}, p=2 prime, 4 nmid 1 => W(1)={2}, F(1)=1, G(1)=2, E(1)=1
    let r1 = build_feature_row("T", "test", &factorize_sieve(1, &sieve), String::new(), &sieve, 100_000, true);
    assert_eq!(r1.failure_count, 1);
    assert_eq!(r1.first_failure_prime, 2);
    assert_eq!(r1.external_failure_count, 1);
    assert_eq!(r1.internal_failure_count, 0);
    assert_eq!(r1.satisfies_pomerance, 0);

    // n = 36 = 2^2 * 3^2: phi(36)=12, divisors={1,2,3,4,6,12} -> p in {2,3,5,7,13}.
    // 2^2 | 36 and 3^2 | 36, so W(36) = {5, 7, 13}: F(36)=3, G(36)=5, H(36)=13, E(36)=3, I(36)=0.
    let r36 = build_feature_row("T", "test", &factorize_sieve(36, &sieve), String::new(), &sieve, 100_000, true);
    assert_eq!(r36.phi_str, "12");
    assert_eq!(r36.candidate_prime_count, 5);
    assert_eq!(r36.failure_count, 3);
    assert_eq!(r36.first_failure_prime, 5);
    assert_eq!(r36.last_failure_prime, 13);
    assert_eq!(r36.external_failure_count, 3);
    assert_eq!(r36.internal_failure_count, 0);
    assert_eq!(r36.prime_prefix_length, 2);
    assert_eq!(r36.first_missing_prime, 5);

    // n = 1806^2 = (2*3*7*43)^2: 5 nmid 1806 yet 4 | phi(1806^2), so 5 in W(1806^2)
    let fac_1806_sq = vec![(2, 2), (3, 2), (7, 2), (43, 2)];
    let r1806 = build_feature_row("T", "test", &fac_1806_sq, "1806".to_string(), &sieve, 100_000, true);
    assert_eq!(r1806.phi_str, "910224");
    assert_eq!(r1806.first_failure_prime, 5);
    assert!(r1806.failure_count >= 1);
    assert_eq!(r1806.computation_complete, 1);
}
