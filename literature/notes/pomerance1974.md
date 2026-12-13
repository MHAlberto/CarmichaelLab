# pomerance1974 — On Carmichael's conjecture

- **Identifier**: `pomerance1974`
- **Title**: On Carmichael's conjecture
- **Authors**: Carl Pomerance
- **Year**: 1974
- **Venue**: Proceedings of the American Mathematical Society 43(2), 297-298
- **DOI**: `10.1090/S0002-9939-1974-0332760-3`
- **Original URL**: https://www.ams.org/journals/proc/1974-043-02/S0002-9939-1974-0332760-3/
- **Publication Status**: peer-reviewed
- **Access Status**: ams-browser-open-access (HTTP 403 to CLI)
- **Local PDF**: `Not downloaded (see access status)`
- **Extracted Text**: `N/A`
- **SHA-256**: `N/A`
- **Exact Pages**: pp. 297-298

## Mathematical Summary
Gives a remarkable sufficient condition for n to be a counterexample to Carmichael's conjecture: if for every prime p, (p-1) | phi(n) implies p^2 | n, then A(phi(n)) = 1. Also connects this to the distribution of primes in arithmetic progressions (first prime p == 1 mod d).

## Definitions Introduced
- Pomerance's sufficient condition for a counterexample.

## Main Theorems
- Pomerance's Criterion (THM-005): If n is a positive integer such that for every prime p with (p-1) | phi(n) we have p^2 | n, then phi(m) = phi(n) implies m = n (so n is a counterexample).

## Relevant Lemmas
- Any m with phi(m) = phi(n) can only be divisible by primes p with (p-1) | phi(n); comparing 2-adic/p-adic valuations forces m = n.

## Proof Techniques
- Divisibility comparison of phi(m) and phi(n)
- Linnik-type prime distribution heuristics

## Hypotheses Used
- Condition: (p-1) | phi(n) => p^2 | n.

## Partial Results
- Shows that disproving the existence of such n is weaker than Carmichael's conjecture, yet already touches deep prime-distribution conjectures.

## Mathematical Obstacles Identified
- Even ruling out Pomerance's condition unconditionally requires controlling primes p == 1 (mod d) beyond current unconditional Linnik bounds.

## Open Problems
- Does any integer n satisfy Pomerance's condition?

## Cross-References
`carmichael1922`, `klee1947`, `luca_pollack2011`

## Relevance to a General Proof
Crucial barrier/benchmark theorem: any proof of Carmichael's conjecture must in particular rule out Pomerance's condition!
