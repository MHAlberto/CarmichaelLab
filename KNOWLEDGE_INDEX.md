# KNOWLEDGE_INDEX.md — Compact Mathematical Knowledge Index

Use this index to locate exact definitions, theorems, equivalences, techniques, and open problems without loading every file.

## Definitions (`knowledge/definitions/core_definitions.md`)
- `DEF-001`: Euler's totient function $\varphi(n)$
- `DEF-002`: Totient preimage $\varphi^{-1}(k)$ and multiplicity $A(k)$
- `DEF-003`: $p$-adic valuation $v_p(n)$ and exact divisibility $p^a \parallel n$
- `DEF-004`: Radical $\operatorname{rad}(n)$
- `DEF-005`: Counterexample (unique-totient integer: $A(\varphi(n)) = 1$)
- `DEF-006`: Totient-preserving transformation $T(n) \neq n, \varphi(T(n)) = \varphi(n)$
- `DEF-007`: Totient value set $V$, counting functions $V(x)$ and $V_c(x)$
- `DEF-008`: Pomerance condition: $(p-1) \mid \varphi(n) \implies p^2 \mid n$

## Elementary & Forced-Divisor Results (`knowledge/theorems/elementary_and_forced_divisors.md`)
- `LEM-001`: Multiplicativity and prime-power formula for $\varphi$
- `LEM-002`: Elimination of odd $n$ and $2 \parallel n$ (forces $4 \mid n$) — *formalized in Lean 4*
- `LEM-003`: Carmichael's prime-insertion principle (1922)
- `LEM-004`: Klee's prime-square forcing lemma & Fermat prime square forcing (1947)
- [LEM-005–008](research/lemmas/LEM-005-008.md) — Support descent, insertion, THM-003 and the squarefree reduction (Lean)
- [LEM-009](research/lemmas/LEM-009.md) — Exact support exchange and divisibility of dropped factors (Lean)
- [LEM-010](research/lemmas/LEM-010.md) — Least omitted prime obstruction (Lean). HYP-001 remains conditional.
- [LEM-011–014](research/lemmas/LEM-011-014.md) — Quadratic case, first nondivisor, dyadic exclusion, progression count (Lean).
- [LEM-015](research/failed_attempts/FAIL-005-006.md) — Obstruction to fixed finite multipliers (Lean).
- [LEM-016](research/lemmas/LEM-016.md) — Weighted progression criterion with bounded prime powers (Lean). HYP-002 and HYP-003 are unproved.
- [LEM-017–019](research/lemmas/LEM-017-019.md) — Recursive obstruction, cofactor exceptions and a finite bound for primes in a progression (Lean). HYP-004 is unproved.
- [LEM-020](research/lemmas/LEM-020.md) — Finite prime-chain majorant (Lean). [STR-005](research/strategies/STR-005.md) applies external analytic results in prose.
- [LEM-021–022](research/lemmas/LEM-021-022.md) — Harmonic mass at a real zero (analytic draft, finite packing verified in Lean).
- [LEM-023–024](research/lemmas/LEM-023-024.md) — Weighted sieve and exceptional progression (analytic draft, finite inequalities verified in Lean).
- [LEM-025–026 / STR-006](research/strategies/STR-006.md) — Finite mass criterion (Lean) and two-scale asymptotic argument (prose, pending independent review).
- [LEM-027](research/lemmas/LEM-027.md) — Short certificate for a remaining pair (Lean).
- [LEM-028–029](research/lemmas/LEM-028-029.md) — Explicit chain bound in prose. Lean verifies the finite transfer from column estimates, power weights and integer comparison.
- [STR-007](research/strategies/STR-007.md) — Explicit thresholds for the two local conditions. The global cutoff still depends on FLP 2.4.
- `THM-001`: Carmichael's elementary forced divisors ($4, 9, 49, 43^2 \mid n$, $n > 10^{37}$)
- `THM-002`: Klee's general forced-divisor theorem ($n > 10^{400}$)
- `THM-003`: **Pomerance's sufficient condition** (1974) — critical proof barrier
- `THM-004`: Historical lower-bound progression ($10^{37} \to 10^{10^{10}}$)

## Analytic & Multiplicity Results (`knowledge/theorems/analytic_and_multiplicity.md`)
- `THM-005`: Erdős's propagation theorem (1958): $A(k_0)=c \implies$ infinitely many $k$ with $A(k)=c$
- `THM-006`: Ford's true order of magnitude of $V(x)$ (1998)
- `THM-007`: Ford's lower bound $n > 10^{10^{10}}$ (1998)
- `THM-008`: Ford's proof of Sierpiński's conjecture: $A(k)=c$ has solutions for all $c \ge 2$ (1999)
- `THM-009`: Luca–Pollack analysis of the Pomerance arithmetic function (2011)
- `THM-010`: Special-case families & function-field analogues (2024–2026)

## Equivalent Formulations (`knowledge/equivalences/reformulations.md`)
- `EQV-001`: $A(k) \neq 1$ for all $k \ge 1$
- `EQV-002`: Non-trivial totient partner for all $n$ with $4 \mid n$
- `EQV-003`: Minimal counterexample & **unitary-divisor obstruction**
- `EQV-004`: Factorized quotient multiset equation
- `EQV-005`: No singleton equivalence classes under $\sim_\varphi$

## Proof Techniques (`knowledge/techniques/proof_techniques.md`)
- `TEC-001`: Totient-preserving factor swaps
- `TEC-002`: Forced-divisor closure
- `TEC-003`: $p$-adic valuation balancing
- `TEC-004`: Pomerance barrier test
- `TEC-005`: Sieve methods & shifted-prime $p-1$ anatomy
- `TEC-006`: Unitary-divisor obstruction hypergraph

## Open Problems (`knowledge/open_problems/open_questions.md`)
- `OP-001`..`OP-005`: Carmichael's conjecture, Pomerance integers, $V_c(x)$ asymptotics, Erdős Problem 694, function-field gap.
