# erdos1958 — Some remarks on Euler's phi function

- **Identifier**: `erdos1958`
- **Title**: Some remarks on Euler's phi function
- **Authors**: P. Erdos
- **Year**: 1958
- **Venue**: Acta Arithmetica 4(1), 10-19
- **DOI**: `N/A`
- **Original URL**: https://eudml.org/doc/206104
- **Publication Status**: peer-reviewed
- **Access Status**: open-access-downloaded (scanned PDF; no embedded OCR layer)
- **Local PDF**: `literature/pdf/1958_erdos_some_remarks_on_eulers_phi_function.pdf`
- **Extracted Text**: `literature/text/1958_erdos_some_remarks_on_eulers_phi_function.txt`
- **SHA-256**: `d41fb1753f17b4ea717a3f21f861aa0931f564ca479ce6ebfe19613ecc71a91e`
- **Exact Pages**: pp. 10-19

## Mathematical Summary
Proves that if there exists at least one k with A(k) = c (for any fixed c >= 1), then there exist infinitely many k with A(k) = c (in fact, a positive proportion or > x^{1-eps} up to x). In particular, if Carmichael's conjecture fails once, it fails infinitely often.

## Definitions Introduced
- Totient multiplicity A(k) = #{m : phi(m) = k}.

## Main Theorems
- Erdos's Propagation Theorem (THM-004): If A(k_0) = c for some k_0, then A(k) = c for infinitely many k (indeed, > x^{1-eps} values k <= x).

## Relevant Lemmas
- Multiplying a unique-totient integer n by a large prime p with no colliding totient factorizations preserves A(phi(n*p)) = A(phi(n)).

## Proof Techniques
- Sieve methods
- Brun's sieve
- Multiplicative perturbation by large primes

## Hypotheses Used
- Assumes existence of a single k_0 with A(k_0) = c.

## Partial Results
- Shows Carmichael's conjecture cannot have finitely many counterexamples.

## Mathematical Obstacles Identified
- Does not rule out the existence of a first counterexample k_0.

## Open Problems
- Erdos-Sierpinski multiplicity spectrum (resolved for c >= 2 by Ford 1999; open for c = 1).

## Cross-References
`ford1998`, `ford1999`

## Relevance to a General Proof
Establishes that a counterexample propagates to a dense-in-log-scale family of counterexamples.
