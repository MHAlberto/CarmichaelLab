# HYPOTHESES.md — Lemmas, Open Hypotheses, and Refutations (`ML-LEM`, `ML-HYP`, `ML-FAIL`)

## Proven Candidate Lemmas (Ready for Lean 4 Formalization by Astra)

- **`ML-LEM-001` [Lema con demostración matemática]:** For any squarefree $a \ge 1$ and prime $p \nmid a$,
  $$W(a^2) \setminus \{p\} \subseteq W((ap)^2), \qquad F((ap)^2) \ge F(a^2) - \mathbf{1}_{p \in W(a^2)}.$$
  *Proof:* $\varphi(a^2) \mid \varphi((ap)^2)$, so every $q \in W(a^2) \setminus \{p\}$ still satisfies $(q - 1) \mid \varphi((ap)^2)$ and $q \nmid ap$.
- **`ML-LEM-002` [Lema con demostración matemática]:** For any powerful integer $n$ ($p^2 \mid n$ for all $p \mid n$) and any prime $p \mid n$,
  $$W(n) \subseteq W(pn), \qquad F(pn) \ge F(n).$$
  *Proof:* $\varphi(pn) = p\varphi(n)$ preserves all divisors of $\varphi(n)$, while the set of primes whose square divides $pn$ is unchanged. Verified with `0/1,268` violations in Dataset A.

## Open Hypotheses (`ML-HYP`)

- **`ML-HYP-001` [Hipótesis abierta]:** $F(n) = 1 \iff n \in \{1, 2, 4\}$.  
  *Evidence:* Verified across all 1,611,433 complete rows of Datasets A, B, C (exact matches: $\{1, 2, 4\}$ in A; $\{1, 4\}$ in B).
- **`ML-HYP-002` [Hipótesis abierta]:** For every squarefree $a \ge 1$ and every **odd** prime $p \nmid a$, $F((ap)^2) \ge F(a^2) + 1$.  
  *Evidence:* **0 decreases** across 102,600 tested pairs in Dataset B for $p \in \{3, 5, 7, 11\}$ (`min_diff = +1` for $p=3,5$; `+2` for $p=7,11$). Note: fails for $p = 2$ (754 decreases of $-1$, smallest $a = 17$).
- **`ML-HYP-003` [Hipótesis abierta]:** There exists an absolute constant $c > 0$ such that $F(a^2) \ge c\,\tau(\varphi(a^2)) / (\log(a^2) + 2)$ for all squarefree $a \ge 2$.  
  *Evidence:* Minimum observed ratio across 611,433 rows (B + C) is `0.90846` at $a = 755{,}666$ ($\tau(\varphi)=64, F=2$).

## Refuted Hypotheses (`ML-FAIL`)

- **`ML-FAIL-001` [Hipótesis refutada]:** *«For all squarefree $a \ge 1$, $F(a^2) \ge \omega(a)$.»*  
  *Refutation:* **10 counterexamples** in Dataset B ($a \le 10^6$). Smallest counterexample: **$a = 442{,}082$** ($n = 195{,}436{,}494{,}724$, $\omega(a) = 3$, $F(a^2) = 2$, $G(a^2) = 3$).
- **`ML-FAIL-002` [Hipótesis refutada]:** *«Multiplying squarefree $a$ by $p = 2$ (for odd $a$) never decreases $F(a^2)$.»*  
  *Refutation:* **754 counterexamples** in $a \le 50{,}000$; smallest is **$a = 17$** ($F(17^2) = 4$, $F(34^2) = 3$, diff $= -1$).
