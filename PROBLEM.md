# Problem Statement: Carmichael's Totient Function Conjecture

## 1. Formal Statement

Let $\varphi : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ denote Euler's totient function, defined by
$$
\varphi(n) = \#\{1 \le a \le n : \gcd(a, n) = 1\} = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right).
$$

**Conjecture (R. D. Carmichael, 1907 / 1922).** For every positive integer $n$, there exists a positive integer $m \neq n$ such that
$$
\varphi(m) = \varphi(n).
$$

### Equivalent Formulation via Preimage Multiplicity

For any positive integer $k$, define the preimage (totient multiplicity) counting function
$$
A(k) = \#\varphi^{-1}(k) = \#\{n \in \mathbb{Z}_{>0} : \varphi(n) = k\}.
$$
Then Carmichael's conjecture states:
$$
A(k) \neq 1 \quad \text{for all } k \in \mathbb{Z}_{>0}.
$$
(Equivalently, whenever $A(k) \ge 1$, we have $A(k) \ge 2$.)

## 2. Explicit Disambiguations (Do Not Confuse)

1. **Not Carmichael numbers**: Composite integers $n$ satisfying $a^{n-1} \equiv 1 \pmod{n}$ for all $\gcd(a, n) = 1$ (proved infinite by Alford–Granville–Pomerance, 1994).
2. **Not Carmichael's $\lambda$-function**: The reduced totient / universal exponent function $\lambda(n)$ of $(\mathbb{Z}/n\mathbb{Z})^\times$.
3. **Not Sierpiński's conjecture** (1960): The stronger claim that for every integer $k \ge 2$, there exists $m$ such that $A(m) = k$ (proved conditionally/unconditionally by Ford 1999 for all $k \ge 2$!). Note that Ford (1999) proved $A(m) = k$ has solutions for every $k \ge 2$, leaving $k = 1$ (Carmichael's conjecture) as the sole open multiplicity.

## 3. Research Priorities & Scope

- **Primary objective**: Construct a complete, rigorous, and formally verifiable (Lean 4 + Mathlib) mathematical proof of Carmichael's conjecture.
- **Methodological priority**: Direct and constructive proofs (e.g., totient-preserving transformations, structural/valuation arguments, divisor-chain constructions), without excluding analytic, algebraic, or conditional methods when mathematically justified.
- **Explicit non-goals**:
  - Do **not** spend compute searching for counterexamples by brute force.
  - Do **not** spend effort improving the known lower bound on a minimal counterexample (already $n > 10^{10^{10}}$ by Ford 1998, extending Klee 1947, Masai–Vallette 1982, Schlafly–Wagon 1994).

## 4. Lean 4 Formal Statement

Located in `lean/CarmichaelLab/Conjecture.lean`:

```lean
import Mathlib

def CarmichaelConjecture : Prop :=
  ∀ n : ℕ, 0 < n →
    ∃ m : ℕ,
      0 < m ∧
      m ≠ n ∧
      Nat.totient m = Nat.totient n
```
