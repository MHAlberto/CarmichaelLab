# Mathematical Proof Techniques (`TEC`)

## TEC-001 — Totient-Preserving Factor Swaps
Given $n$, decompose $n = A \cdot B$ with $\gcd(A, B) = 1$ (or controlled $\gcd$) and replace $A$ by $A' \neq A$ such that $\varphi(A') = \varphi(A)$ and $\gcd(A', B) = 1$ (or $\varphi(A'B) = \varphi(AB)$ accounting for shared primes).
- **Example (non-coprime swap)**: If $p \parallel n$, $p = 2^k + 1$, and $2 \mid (n/p)$, then replacing $p$ by $2^k$ multiplies $v_2(n)$ by adding $k$ to the exponent of $2$, preserving $\varphi$.
- **Strength**: Directly constructive; naturally formalizable in Lean 4.
- **Limitation**: Needs a systematic case cover over all possible prime-factor structures so no "locked" configuration escapes.

## TEC-002 — Forced-Divisor Closure (Carmichael–Klee–Schlafly–Wagon)
Assuming $A(\varphi(n)) = 1$, iteratively deduce primes $p$ that must divide $n$ (or $p^2 \mid n$) from expressions $p = 1 + \varphi(n)/\varphi(n/d)$.
- **Strength**: Produces massive lower bounds and tight local constraints on small primes dividing $n$.
- **Limitation**: Finite closure alone cannot prove non-existence; would require an infinite descent or an unconditional theorem guaranteeing that some generated $1 + d'$ is prime and does not divide $n$.

## TEC-003 — $p$-adic Valuation Balancing
Analyze $v_q(\varphi(n)) = \max(0, v_q(n)-1) + \sum_{p \mid n} v_q(p-1)$ across primes $q$, especially $q = 2$ and the largest prime factor $P^+(n)$ or $P^+(\varphi(n))$.
- **Key observation**: If $p = P^+(n)$ is the largest prime factor of $n$, then $p$ cannot divide $q - 1$ for any prime $q \mid n$. Thus $v_p(\varphi(n)) = v_p(n) - 1$.
  - For this largest prime, if $p \parallel n$, then $p \nmid \varphi(n)$ and $\varphi(n/p) = \varphi(n)/(p-1)$. For an arbitrary prime $p\parallel n$, the quotient formula still holds, but $p\nmid\varphi(n)$ requires that no prime $q\mid n$ satisfy $q\equiv1\pmod p$. For example, $3\parallel21$ but $3\mid\varphi(21)=12$ (FAIL-002).
  - Note: Even for $p = P^+(n)$, $p^2 \mid n$ is NOT automatically ruled out (Pomerance's condition requires $p^2 \mid n$ for all primes with $p-1 \mid \varphi(n)$).

## TEC-004 — Pomerance Barrier Test
Before investing heavily in any proposed proof strategy, test whether the argument would also rule out integers $n$ satisfying Pomerance's condition (`THM-003`):
$$
\forall p \text{ prime},\quad (p - 1) \mid \varphi(n) \implies p^2 \mid n.
$$
If a proposed argument does not engage with the primes $p \equiv 1 \pmod d$ (or explain why $n$ cannot satisfy Pomerance's condition), the argument has a hidden gap!

## TEC-005 — Sieve Methods & Anatomy of Shifted Primes
Used by Erdős (1958), Ford (1998, 1999), and Luca–Pollack (2011) to study the distribution of $p - 1$ among divisors of $k$, controlling $V(x)$ and $V_c(x)$.
- **Limitation**: Sieve methods yield asymptotic or "almost all" statements, whereas Carmichael's conjecture is a universal ($\forall n$) statement.

## TEC-006 — Unitary-Divisor Obstruction Analysis
Using `EQV-003`, every unitary divisor $d \mid n$ has its entire alternate fiber $\varphi^{-1}(\varphi(d)) \setminus \{d\}$ "blocked" by primes dividing $n/d$. Analyzing the hypergraph of blocking primes across all unitary divisors $d \mid n$ turns Carmichael's conjecture into a combinatorial/number-theoretic hitting-set problem.
