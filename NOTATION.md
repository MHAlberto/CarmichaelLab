# Mathematical Notation

This document standardizes all symbols used across `knowledge/`, `research/`, `python/`, `rust/`, `lean/`, and `paper/`.

## Core Number-Theoretic Symbols

| Symbol | Meaning | Lean 4 / Mathlib |
|---|---|---|
| $\mathbb{N}$ | Nonnegative integers $\{0, 1, 2, \dots\}$ | `ℕ` |
| $\mathbb{Z}_{>0}$ | Positive integers $\{1, 2, 3, \dots\}$ | `{n : ℕ // 0 < n}` or `0 < n` |
| $\mathbb{P}$ | Set of prime numbers $\{2, 3, 5, \dots\}$ | `{p : ℕ // Nat.Prime p}` |
| $p, q, r$ | Prime numbers | `p q r : ℕ`, `hp : p.Prime` |
| $v_p(n)$ | $p$-adic valuation of $n$ (largest $e$ with $p^e \mid n$) | `n.factorization p` or `padicValNat p n` |
| $p^a \parallel n$ | Exact divisibility: $p^a \mid n$ and $p^{a+1} \nmid n$ ($v_p(n) = a$) | `n.factorization p = a` |
| $\operatorname{rad}(n)$ | Radical of $n$: $\prod_{p \mid n} p$ | `∏ p ∈ n.primeFactors, p` |
| $\omega(n)$ | Number of distinct prime factors of $n$ | `n.primeFactors.card` |
| $\Omega(n)$ | Number of prime factors of $n$ with multiplicity | `n.primeFactorsList.length` |
| $\tau(n)$ or $d(n)$ | Number of positive divisors of $n$ | `n.divisors.card` |
| $\varphi(n)$ | Euler's totient function | `Nat.totient n` |
| $\varphi^{-1}(k)$ | Preimage $\{n \in \mathbb{Z}_{>0} : \varphi(n) = k\}$ | — |
| $A(k)$ | Totient multiplicity $\#\varphi^{-1}(k)$ | `CarmichaelLab.totientMultiplicity k` |
| $V$ | Set of totient values (valences): $\{\varphi(n) : n \ge 1\}$ | — |
| $V(x)$ | Counting function $\#\{k \le x : A(k) \ge 1\}$ | — |
| $N(x)$ | Minimal counterexample notation (when assuming $A(\varphi(n)) = 1$) | — |

## Structural & Counterexample Notation

- A positive integer $n$ is a **counterexample** (or **unique-totient integer**) if $A(\varphi(n)) = 1$, i.e., $\varphi(m) = \varphi(n) \implies m = n$.
- $n_0$ denotes a **minimal counterexample** (smallest $n \in \mathbb{Z}_{>0}$ with $A(\varphi(n)) = 1$, assuming one exists).
- For any $d \mid n$, a **totient-preserving transformation** is a map $T$ on a subset of $\mathbb{Z}_{>0}$ such that $T(n) \neq n$ and $\varphi(T(n)) = \varphi(n)$.
- Standard factorized representation: $n = \prod_{i=1}^{r} p_i^{a_i}$ with $p_1 < p_2 < \dots < p_r$ prime and $a_i \ge 1$.

## Persistent Knowledge Identifiers

| Prefix | Meaning | Directory |
|---|---|---|
| `DEF-xxx` | Mathematical definition | `knowledge/definitions/` |
| `THM-xxx` | Known proven theorem (with literature citation) | `knowledge/theorems/` |
| `LEM-xxx` | Known or auxiliary lemma | `knowledge/theorems/` or `research/lemmas/` |
| `EQV-xxx` | Equivalent formulation of Carmichael's conjecture | `knowledge/equivalences/` |
| `TEC-xxx` | Mathematical proof technique | `knowledge/techniques/` |
| `HYP-xxx` | Unproven hypothesis / conjecture | `research/hypotheses/` |
| `PRF-xxx` | Candidate or verified proof | `research/proofs/` |
| `FAIL-xxx` | Refuted / failed strategy or attempt | `research/failed_attempts/` |
| `EXP-xxx` | Computational experiment | `python/experiments/` |
| `DISC-xxx` | Potential new mathematical discovery | `research/discoveries/` |
