# Equivalent Formulations (`EQV`)

## EQV-001 — Preimage Cardinality Formulation
Carmichael's conjecture holds if and only if
$$
\forall k \in \mathbb{Z}_{>0}, \quad A(k) \neq 1.
$$
Equivalently, $V_1(x) = 0$ for all $x \ge 1$.

## EQV-002 — Existence of a Non-Trivial Totient-Preserving Partner
Carmichael's conjecture holds if and only if for every $n \in \mathbb{Z}_{>0}$ with $4 \mid n$, there exists $m \in \mathbb{Z}_{>0}$ with $m \neq n$ and $\varphi(m) = \varphi(n)$.
(Reduction to $4 \mid n$ is immediate by `LEM-002`.)

## EQV-003 — Minimal Counterexample Reformulation
Carmichael's conjecture holds if and only if there is no minimal counterexample $n_0 \ge 1$, where $n_0$ satisfies:
1. $A(\varphi(n_0)) = 1$, and
2. For every proper divisor $d \mid n_0$ ($d < n_0$), $A(\varphi(d)) \ge 2$.
Note: In fact, any counterexample $n_0$ has the property that for every unitary divisor $d \mid n_0$, any $m' \neq d$ with $\varphi(m') = \varphi(d)$ must satisfy $\gcd(m', n_0/d) > 1$! Otherwise $m = m' \cdot (n_0/d)$ would be a distinct solution to $\varphi(m) = \varphi(n_0)$.
This **unitary-divisor obstruction** is one of the strongest structural formulations for a direct proof:
> $n$ is a counterexample $\implies$ for every unitary divisor $d \mid n$, **every** $m' \in \varphi^{-1}(\varphi(d)) \setminus \{d\}$ shares a prime factor with $n/d$.

## EQV-004 — Factorized Quotient Equation
Writing $n = \prod_p p^{a_p}$ and $m = \prod_p p^{b_p}$, the equation $\varphi(m) = \varphi(n)$ is equivalent to:
$$
\prod_{p \mid m} p^{b_p - 1}(p - 1) = \prod_{p \mid n} p^{a_p - 1}(p - 1).
$$
Carmichael's conjecture asserts that for every finite multiset of primes $\{p^{a_p}\}$, there exists a distinct finite multiset $\{q^{b_q}\}$ producing the exact same prime factorization on both sides.

## EQV-005 — Non-Existence of Isolated Vertices in the Totient Equivalence Relation
Define the equivalence relation $a \sim_\varphi b \iff \varphi(a) = \varphi(b)$ on $\mathbb{Z}_{>0}$. Carmichael's conjecture states that $\sim_\varphi$ has no singleton equivalence classes.
