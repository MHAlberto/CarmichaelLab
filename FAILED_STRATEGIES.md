# FAILED_STRATEGIES.md — Index of Discarded / Refuted Approaches

Record every refuted proof strategy (`FAIL-xxx`) here with a 2-line summary and link to `research/failed_attempts/` so Astra never repeats dead ends.

## Historical Pitfalls (Pre-seeded from Literature)

- **`FAIL-HIST-001` — Naive prime-replacement without handling $4 \mid n$ collision (`carmichael1907`)**: Replacing a prime factor $p$ by $q$ fails when every candidate prime $q = 1 + \varphi(d)$ already divides $n$.
- **`FAIL-HIST-002` — Finite forced-divisor expansion (`carmichael1922` → `ford1998`)**: Iterating Klee's forced-divisor rules raises lower bounds ($10^{37} \to 10^{10^{10}}$) but cannot terminate in a contradiction without a general theorem guaranteeing an unbounded supply of primes $p \equiv 1 \pmod d$ not dividing $n$.
- **`FAIL-HIST-003` — Arguments ignoring the Pomerance Barrier (`pomerance1974`)**: Any strategy that does not rule out integers satisfying $(p-1) \mid \varphi(n) \implies p^2 \mid n$ cannot prove Carmichael's conjecture.

## Astra Research Attempts

*(None recorded yet — infrastructure phase only.)*
