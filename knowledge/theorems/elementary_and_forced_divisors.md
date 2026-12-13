# Elementary Theorems & Forced-Divisor Criteria (`THM`, `LEM`)

## LEM-001 — Multiplicativity and Prime-Power Formula
1. If $\gcd(a, b) = 1$, then $\varphi(ab) = \varphi(a)\varphi(b)$.
2. For prime $p$ and $a \ge 1$, $\varphi(p^a) = p^{a-1}(p-1)$.
3. For any $a, b \ge 1$, $\varphi(ab) = \varphi(a)\varphi(b)\frac{d}{\varphi(d)}$ where $d = \gcd(a, b)$.
- **Status**: Proven (classical; formalized in Mathlib `Nat.totient_mul`, `Nat.totient_prime_pow`).

## LEM-002 — Parity and Elimination of $v_2(n) \in \{0, 1\}$
If $n$ is odd, $\varphi(2n) = \varphi(n)$ and $2n \neq n$. If $2 \parallel n$, $\varphi(n/2) = \varphi(n)$ and $n/2 \neq n$.
- **Corollary**: Every counterexample $n$ satisfies $4 \mid n$ (i.e., $v_2(n) \ge 2$).
- **Reference**: `carmichael1907`, `carmichael1922`.

## LEM-003 — Basic Prime-Insertion Principle (Carmichael 1922)
Let $n$ be a counterexample to Carmichael's conjecture. Suppose $d \mid n$ and $p = 1 + \varphi(d)$ is prime. If $\gcd(d, n/d) = 1$ (i.e., $d$ is a unitary divisor of $n$) and $p \nmid n$, then $m = p \cdot (n/d)$ satisfies $m \neq n$ and $\varphi(m) = \varphi(p)\varphi(n/d) = \varphi(d)\varphi(n/d) = \varphi(n)$, contradiction. Hence $p \mid n$.
- **Generalization (non-unitary $d$)**: If $d \mid n$ satisfies $\gcd(d, n/d) = 1$ or more generally if $\varphi(n/d) = \varphi(n)/\varphi(d)$ (which holds iff every prime $q \mid d$ with $q \mid (n/d)$ is handled via $q \mid \dots$; precisely, $\varphi(n) = (p-1)\varphi(n/d)$ when $p-1 = \varphi(n)/\varphi(n/d)$ and $p \nmid (n/d)$), then $p \mid (n/d)$ is forced!
- **Reference**: `carmichael1922`, `klee1947`.

## LEM-004 — Klee's Prime-Square Forcing Lemma (Klee 1947)
Let $n$ be a counterexample with $v_p(n) = 1$ (so $p \parallel n$). If $p - 1 = \varphi(d)$ for some integer $d$ with $\gcd(d, n/p) = 1$ (or more generally if replacing $p$ by $d$ preserves $\varphi$), then $m = d \cdot (n/p)$ satisfies $\varphi(m) = \varphi(n)$ and $m \neq n$, contradiction.
In particular:
- If $p \mid n$ and there exists $d \neq p$ with $\varphi(d) = p - 1$ and $\gcd(d, n/p) = 1$, then $p^2 \mid n$.
- **Example**: Since $4 \mid n$, taking $d = 2$ (using $\varphi(n) = 2 \cdot \varphi(n/2)$) gives $p = 2 + 1 = 3 \mid n$. If $3 \parallel n$, then $\varphi(n/3) = \varphi(n)/2 = \varphi(n/2)$? Wait: $\varphi(n) = \varphi(3)\varphi(n/3) = 2\varphi(n/3) = \varphi(2 \cdot n/3)$ since $2 \mid (n/3)$! Because $2 \mid (n/3)$, $\varphi(2 \cdot (n/3)) = 2 \varphi(n/3) = \varphi(n)$ and $2n/3 \neq n$! Thus $3^2 \mid n$ is forced immediately!
- **General 2-factor rule**: If $p$ is a Fermat prime $p = 2^k + 1$ with $2^k \mid (n/p)$ (wait: $2 \mid n/p$ suffices! Because $\varphi(2^k \cdot (n/p)) = 2^k \varphi(n/p) = (p-1)\varphi(n/p) = \varphi(n)$ whenever $2 \mid (n/p)$!). Therefore, for **every** Fermat prime $p = 2^k + 1$: if $p \mid n$ (and $4 \mid n$), then $p^2 \mid n$!
- **Reference**: `carmichael1922`, `klee1947`.

## THM-001 — Carmichael's Elementary Forced Divisors (1922)
Every counterexample $n$ to Carmichael's conjecture satisfies:
- $4 \mid n$, $3^2 \mid n$, $7^2 \mid n$, $43^2 \mid n$, ...
- Every prime $p$ of the form $1 + \prod_{i} q_i^{b_i}$ formed from prime-power divisors of $n$ (in the sense of LEM-003) divides $n$.
- $n > 10^{37}$.
- **Reference**: `carmichael1922` (pp. 109–110).

## THM-002 — Klee's General Forced-Divisor Theorem (1947)
Let $n$ be a counterexample. Suppose $n = \prod p_i^{a_i}$ and let $P = \prod_{i \in I} p_i^{b_i}$ with $0 \le b_i \le a_i$ such that $q = 1 + \varphi(n)/\varphi(n/P)$ is prime. Then $q \mid (n/P)$ (in particular $q \mid n$). Using this iteratively, Klee proved $n > 10^{400}$.
- **Reference**: `klee1947` (pp. 1183–1186).

## THM-003 — Pomerance's Sufficient Condition (1974)
Let $n \in \mathbb{Z}_{>0}$. If for every prime $p$,
$$
(p - 1) \mid \varphi(n) \implies p^2 \mid n,
$$
then $A(\varphi(n)) = 1$ (i.e., $n$ is a counterexample to Carmichael's conjecture).
- **Proof sketch**: Suppose $\varphi(m) = \varphi(n)$. Every prime $p \mid m$ satisfies $(p-1) \mid \varphi(m) = \varphi(n)$, hence $p^2 \mid n$, so $\operatorname{rad}(m) \mid \operatorname{rad}(n)$. Write $n/m$ in prime powers: if any prime $p \mid n$ had $v_p(m) = 0$, then comparing $\varphi(m) = \varphi(n)$ yields a contradiction via prime-power product comparison (specifically, $m \cdot \prod_{p \mid m}(1 - 1/p) = n \cdot \prod_{p \mid n}(1 - 1/p)$ forces $m = n$ once one checks $v_p(m)$ cannot drop to $0$ without raising another prime's exponent). *Note: Verify exact 1-page proof in `pomerance1974` when using as a lemma.*
- **Strategic significance**: Any proof of Carmichael's conjecture **must** prove that no integer $n$ satisfies Pomerance's condition — i.e., for every $n \ge 1$, there exists a prime $p$ such that $(p-1) \mid \varphi(n)$ and $p^2 \nmid n$.
- **Reference**: `pomerance1974` (pp. 297–298).

## THM-004 — Historical Progression of Lower Bounds on Counterexamples
If $n$ is a counterexample to Carmichael's conjecture, then:
- $n > 10^{37}$ (`carmichael1922`)
- $n > 10^{400}$ (`klee1947`)
- $n > 10^{10{,}000}$ (`masai_vallette1982`)
- $n > 10^{10{,}000{,}000}$ (`schlafly_wagon1994`)
- $n > 10^{10^{10}}$ (`ford1998`)
- **Research note**: Improving these lower bounds is explicitly **not** a goal of CarmichaelLab.
