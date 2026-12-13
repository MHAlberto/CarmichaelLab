# Core Definitions (`DEF`)

## DEF-001 — Euler's Totient Function
For $n \in \mathbb{Z}_{>0}$,
$$
\varphi(n) = \#\{a \in \mathbb{Z} : 1 \le a \le n,\ \gcd(a, n) = 1\}.
$$
If $n = \prod_{i=1}^r p_i^{a_i}$ is the prime factorization of $n$, then
$$
\varphi(n) = \prod_{i=1}^r p_i^{a_i - 1}(p_i - 1) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right).
$$
- **Lean 4**: `Nat.totient` (`Mathlib.Data.Nat.Totient`).

## DEF-002 — Totient Preimage & Multiplicity $A(k)$
For $k \in \mathbb{Z}_{>0}$, the **totient preimage** (or **fiber**) of $k$ is
$$
\varphi^{-1}(k) = \{n \in \mathbb{Z}_{>0} : \varphi(n) = k\},
$$
and the **totient multiplicity** (or **valence**) of $k$ is
$$
A(k) = \#\varphi^{-1}(k).
$$
- **Status**: Finite for every $k \ge 1$ because $\varphi(n) \ge \sqrt{n/2}$ for all $n \ge 1$ (in fact $\varphi(n) \gg n / \log\log n$).
- **References**: `carmichael1907`, `erdos1958`, `ford1998`.

## DEF-003 — $p$-adic Valuation and Exact Divisibility
For a prime $p$ and $n \in \mathbb{Z}_{>0}$, $v_p(n) = \max\{e \ge 0 : p^e \mid n\}$. We write $p^a \parallel n$ when $v_p(n) = a$.
- **Totient valuation identity**:
$$
v_q(\varphi(n)) = \max(0, v_q(n) - 1) + \sum_{\substack{p \mid n \\ p \text{ prime}}} v_q(p - 1).
$$

## DEF-004 — Radical of an Integer
For $n \in \mathbb{Z}_{>0}$, $\operatorname{rad}(n) = \prod_{p \mid n} p$ (with $\operatorname{rad}(1) = 1$). Note that
$$
\varphi(n) = \frac{n}{\operatorname{rad}(n)} \cdot \varphi(\operatorname{rad}(n)).
$$

## DEF-005 — Counterexample (Unique-Totient Integer)
A positive integer $n$ is a **counterexample** to Carmichael's conjecture (or a **unique-totient integer**) if $A(\varphi(n)) = 1$, i.e., for all $m \in \mathbb{Z}_{>0}$, $\varphi(m) = \varphi(n) \implies m = n$.
- **Reference**: `carmichael1922`.

## DEF-006 — Totient-Preserving Transformation
Given a domain $D \subseteq \mathbb{Z}_{>0}$, a map $T : D \to \mathbb{Z}_{>0}$ is a **totient-preserving transformation** on $D$ if for every $n \in D$, $T(n) \neq n$ and $\varphi(T(n)) = \varphi(n)$.
- **Example**: On $D = \{n : 2 \nmid n\}$, $T(n) = 2n$ is totient-preserving. On $D = \{n : 2 \parallel n\}$, $T(n) = n/2$ is totient-preserving.

## DEF-007 — Totient Value Set $V$ and Counting Function $V(x)$
$V = \{\varphi(n) : n \in \mathbb{Z}_{>0}\} = \{k \ge 1 : A(k) \ge 1\}$, $V(x) = \#(V \cap [1, x])$, and $V_c(x) = \#\{k \le x : A(k) = c\}$.
- **Reference**: `ford1998`, `ford1999`.

## DEF-008 — Pomerance Condition
A positive integer $n$ satisfies **Pomerance's condition** if for every prime $p$:
$$
(p - 1) \mid \varphi(n) \implies p^2 \mid n.
$$
- **Reference**: `pomerance1974`, `luca_pollack2011`.
