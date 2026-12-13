# Analytic & Multiplicity Theorems (`THM`)

## THM-005 — Erdős's Propagation Theorem (1958)
If there exists at least one integer $k_0 \ge 1$ with $A(k_0) = c$ (for any fixed $c \ge 1$), then for every $\varepsilon > 0$ and sufficiently large $x$,
$$
V_c(x) = \#\{k \le x : A(k) = c\} > x^{1-\varepsilon}.
$$
In particular, if Carmichael's conjecture has a single counterexample ($c = 1$), then it has infinitely many counterexamples.
- **Proof idea**: Multiply a unique-totient integer $n_0$ by carefully chosen large primes $p$ such that $p - 1$ introduces no new totient collisions.
- **Reference**: `erdos1958` (pp. 10–19).

## THM-006 — Ford's Order of Magnitude of $V(x)$ (1998)
Let $V(x) = \#\{k \le x : A(k) \ge 1\}$. Then
$$
V(x) \asymp \frac{x}{\log x} \exp\!\left( C (\log\log\log x - \log\log\log\log x)^2 + D \log\log\log x - \left(D + \frac{1}{2} - 2C\right)\log\log\log\log x \right)
$$
for explicit constants $C, D > 0$ determined by the saddle-point equation for shifted primes.
- **Reference**: `ford1998` (`literature/pdf/1998_ford_distribution_of_totients.pdf`, Theorem 1).

## THM-007 — Ford's Lower Bound on Counterexamples (1998)
Any counterexample $n$ to Carmichael's conjecture satisfies $n > 10^{10^{10}}$.
- **Reference**: `ford1998` (`literature/pdf/1998_ford_distribution_of_totients.pdf`).

## THM-008 — Ford's Resolution of Sierpiński's Conjecture (1999)
For every integer $c \ge 2$, there exist infinitely many positive integers $k$ such that $A(k) = c$. Moreover, $V_c(x) \gg_c V(x)$ (actually $V_c(x) > x^{1-\varepsilon}$ or positive density in $V(x)$ in appropriate ranges).
- **Consequence**: Among all positive integers $c \ge 1$, **$c = 1$ (Carmichael's conjecture) is the only open case** of the question "does $A(k) = c$ have a solution?"
- **Reference**: `ford1999` (`literature/pdf/1999_ford_number_of_solutions_of_phi_x_eq_m.pdf`, Theorem 1).

## THM-009 — Luca–Pollack Analysis of the Pomerance Function (2011)
Define $F(n)$ related to the count of primes $p$ with $(p-1) \mid \varphi(n)$ and $p^2 \nmid n$ (arising from Pomerance's 1974 criterion `THM-003`). Luca and Pollack determine the normal order and distribution of this arithmetic function, confirming that Pomerance's condition fails with overwhelming probability for typical $n$, while highlighting the analytic obstruction to ruling out all $n$.
- **Reference**: `luca_pollack2011` (`literature/pdf/2011_luca_pollack_arithmetic_function_carmichaels_conjecture.pdf`).

## THM-010 — Special-Case Families & Function-Field Analogues (2024–2026)
- **Function fields** (`li_sha2024`): Analogues of Carmichael's and Sierpiński's conjectures over $\mathbb{F}_q[x]$ exhibit both parallels and structural divergences from $\mathbb{Z}$.
- **Structured integer families** (`shannon_shiue_he2025`, `he2026` [preprint]): Explicit constructive pairings verify $A(k) \neq 1$ for families such as $k = 2^a$, $k = 2p^s$, and $k = qp^s$.
