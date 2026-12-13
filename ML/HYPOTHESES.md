# HYPOTHESES.md — Lemmas, Open Hypotheses, and Refutations (`ML-LEM`, `ML-HYP`, `ML-FAIL`)

## Proven Candidate Lemmas (Ready for Lean 4 Formalization by Astra)

- **`ML-LEM-001` [Lema con demostración matemática]:** For any squarefree $a \ge 1$ and prime $p \nmid a$,
  $$W(a^2) \setminus \{p\} \subseteq W((ap)^2), \qquad F((ap)^2) \ge F(a^2) - \mathbf{1}_{p \in W(a^2)}.$$
  *Proof:* $\varphi(a^2) \mid \varphi((ap)^2)$, so every $q \in W(a^2) \setminus \{p\}$ still satisfies $(q - 1) \mid \varphi((ap)^2)$ and $q \nmid ap$.
- **`ML-LEM-002` [Lema con demostración matemática]:** For any powerful integer $n$ ($p^2 \mid n$ for all $p \mid n$) and any prime $p \mid n$,
  $$W(n) \subseteq W(pn), \qquad F(pn) \ge F(n).$$
  *Proof:* $\varphi(pn) = p\varphi(n)$ preserves all divisors of $\varphi(n)$, while the set of primes whose square divides $pn$ is unchanged. Verified with `0/4,496` violations in Dataset A ($n \le 5 \times 10^6$; strict gain rate $91.68\%$).
- **`ML-LEM-003` [Lema con demostración matemática + certificado computacional]:** For every prime $r < 100{,}000$ (all $9{,}592$ primes below $100{,}000$),
  $$(r - 1) \mid \varphi\!\left(\left(\prod_{\substack{\ell < r \\ \ell \in \mathbb{P}}} \ell\right)^2\right).$$
  *Consequence:* By `LEM-010`, any Pomerance integer $n$ must be divisible by $p^2$ for every prime $p < 100{,}000$ (in particular, $n > 10^{86{,}585}$), and for every $n$ whose first missing prime is $r < 100{,}000$, we have $G(n) \le r$ and $F(n) \ge 1$.
- **`ML-LEM-004` [Lema con demostración matemática — Primos de Fermat y $E(n) = 0$]:** Let $F_i = 2^{2^i} + 1$ ($i = 0, 1, 2, 3, 4$) be the five Fermat primes $3, 5, 17, 257, 65537$, and set $n_k = 2 \prod_{i=0}^{k} F_i$ for $k \in \{-1, 0, 1, 2, 3, 4\}$ (with $n_{-1} = 2$). Then $E(n_k) = 0$ identically (in particular, $n_4 = 8{,}589{,}934{,}590$ also has zero external witnesses).
  *Proof:* $\varphi(n_k) = \prod_{i=0}^{k} 2^{2^i} = 2^{2^{k+1} - 1}$ is a pure power of $2$. Every divisor $d \mid \varphi(n_k)$ has the form $d = 2^m$ with $0 \le m \le 2^{k+1} - 1$. A number $p = 2^m + 1$ is prime only if $m = 0$ ($p = 2 \mid n_k$) or $m = 2^j$ with $0 \le j \le k$ ($p = F_j \mid n_k$). Thus no prime $p \nmid n_k$ satisfies $(p - 1) \mid \varphi(n_k)$, so $E(n_k) = 0$. (Note: $F(n_k) = k + 2 \ge 1$ because every prime factor of $n_k$ divides $n_k$ only to the first power, so all $k+2$ witnesses are internal.)

## Open Hypotheses (`ML-HYP`)

- **`ML-HYP-001` [Hipótesis abierta]:** $F(n) = 1 \iff n \in \{1, 2, 4\}$.  
  *Evidence (`ML-EXP-002`):* Verified across all **8,046,904** complete evaluations (Dataset A $n \le 5 \times 10^6$: $\{1, 2, 4\}$; Dataset B $a \le 5 \times 10^6$: $\{1, 4\}$; Dataset C v2: only $a = 2$).
- **`ML-HYP-002b` [Hipótesis abierta — refinamiento tras refutación `ML-FAIL-003`]:**
  1. For every squarefree $a \ge 1$ and every **odd** prime $p \nmid a$, $F((ap)^2) \ge F(a^2)$ (non-decreasing).
  2. For $p = 3$ and every squarefree $a$ with $3 \nmid a$, $F((3a)^2) \ge F(a^2) + 1$ (strict increase).
  *Evidence (`ML-EXP-002`):* **0 decreases** ($\Delta < 0$) across **2,530,000+ odd-prime insertion pairs** ($p \in \{3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 101, 257, 467, 1009\}$), in sharp contrast to $p = 2$ (**25,495 decreases** in 1,013,217 pairs). For $p = 3$, **0** cases with $\Delta \le 0$ across **759,910 pairs**.
- **`ML-HYP-003` [Hipótesis abierta — bajo vigilancia asintótica]:** There exists an absolute constant $c > 0$ (or slowly varying lower envelope in $\tau_{\text{even}}(\varphi)$ and $\log n$) controlling $F(a^2)$ from below.  
  *Evidence (`ML-EXP-002`):* The linear ratio $F(a^2)(\log(a^2) + 2)/\tau(\varphi(a^2))$ drifted downward across decades (`1.378` $\to$ `1.051` $\to$ `0.875` $\to$ `0.764` at $a = 4{,}392{,}338 = 2 \cdot 47 \cdot 46727$), whereas the even-divisor ratio $F(a^2)(\log(a^2) + 2)/\tau_{\text{even}}(\varphi(a^2))$ reached minimum `0.9010` at $a = 2{,}229{,}218 = 2 \cdot 257 \cdot 4337$. See `M12` exact lower-envelope LP bound for the refined exponent.
- **`ML-HYP-004` [Hipótesis abierta]:** $E(n) = 0$ if and only if $n = 2 \prod_{i=0}^{k} F_i$ is a product of consecutive Fermat primes $F_i = 2^{2^i} + 1$ ($k \ge -1$, with empty product giving $n = 2$).  
  *Evidence (`ML-EXP-002`):* Across all $1 \le n \le 5 \times 10^6$, **only 5 integers** have $E(n) = 0$: $\{2, 6, 30, 510, 131{,}070\}$.

## Refuted Hypotheses (`ML-FAIL`)

- **`ML-FAIL-001` [Hipótesis refutada]:** *«For all squarefree $a \ge 1$, $F(a^2) \ge \omega(a)$.»*  
  *Refutation (`ML-EXP-002`):* **47 counterexamples** in Dataset B ($a \le 5 \times 10^6$). Every single violation has $\omega(a) = 3$, $F(a^2) = 2$, $\tau(\varphi(a^2)) = 64$, of the form $a = 2 p_1 p_2$ with two safe primes $p_1, p_2$ (smallest: **$a = 442{,}082 = 2 \cdot 47 \cdot 4703$**).
- **`ML-FAIL-002` [Hipótesis refutada]:** *«Multiplying squarefree $a$ by $p = 2$ (for odd $a$) never decreases $F(a^2)$.»*  
  *Refutation (`ML-EXP-002`):* **25,495 decreases** ($\Delta = -1$) across $1{,}013{,}217$ pairs in $a \le 2.5 \times 10^6$; smallest is **$a = 17$** ($F(17^2) = 4$, $F(34^2) = 3$).
- **`ML-FAIL-003` [Hipótesis refutada — era `ML-HYP-002` en Iteración 001]:** *«For every squarefree $a \ge 1$ and every odd prime $p \nmid a$, $F((ap)^2) \ge F(a^2) + 1$.»*  
  *Refutation (`ML-EXP-002`):* Fails with $\Delta = 0$ (stagnation, though never $\Delta < 0$) for multiple odd primes, including:
  - $p = 5$ at $a = 642{,}001 = 401 \cdot 1601$ ($F(a^2) = F((5a)^2) = 27$),
  - $p = 17$ at $a = 34{,}954$ ($F = 4 \to 4$, 6 cases),
  - $p = 23$ at $a = 1{,}013$ ($F = 7 \to 7$),
  - $p = 4703$ at $a = 94 = 2 \cdot 47$ ($a p = 442{,}082$, $F = 2 \to 2$).
