# HYPOTHESES.md — Lemmas, Open Hypotheses, and Refutations (`ML-LEM`, `ML-HYP`, `ML-FAIL`)

## Proven Candidate Lemmas (Full Proofs in [NEW_LEMMAS.md](NEW_LEMMAS.md))

- **`ML-LEM-001` [Demostrado — consecuencia elemental]:** $W(a^2) \setminus \{p\} \subseteq W((ap)^2)$, $F((ap)^2) \ge F(a^2) - \mathbf{1}_{p \in W(a^2)}$.
- **`ML-LEM-002` [Demostrado — consecuencia elemental]:** For powerful $n$ and $p \mid n$, $W(n) \subseteq W(pn)$ and $F(pn) \ge F(n)$ (`0/4,496` violations).
- **`ML-LEM-003` [Verificado computacionalmente — método de Pomerance 1974]:** $(r-1) \mid \varphi((\prod_{\ell < r}\ell)^2)$ for all $9{,}592$ primes $r < 100{,}000$ ($n > 10^{86{,}585}$).
- **`ML-LEM-004` [Demostrado — consecuencia elemental]:** $E(2\prod_{i=0}^k F_i) = 0$ for all five Fermat primes ($k \in \{-1, 0, 1, 2, 3, 4\}$, verified on $n_4 = 8{,}589{,}934{,}590$).
- **`ML-LEM-005` [Demostrado — reformulación estructural (M. H. Alberto)]:** $W(a^2) \setminus P_k \subseteq W(a_k^2)$ and $C_k = T(S_0 \cup P_k) \setminus S_0$ (order-invariant; $C_k = C_{k-1} \iff B_{p_k}(a_{k-1}) = \varnothing$).
- **`ML-LEM-006` [Demostrado — potencialmente original (afilado sobre $S_*$)]:** Deletion Lemma ($W((a_*/p)^2) = \{p\}$), generalized deletion ($1 \le F(a_B^2) \le r$), quadratic divisibility ($p(p-1)^2 \mid \varphi(a_*^2)$), and pointwise half-bound $2v_q(p-1) \le v_q(\varphi(a_*^2))$ for all $p, q \in S_*$.
- **`ML-LEM-007` [Demostrado — reducción potencialmente original]:** For absorbed $p \in W(a^2)$, $B_p(a) = \{d + 1 \in \mathbb{P} : d \in D_{\mathrm{new}}(a, p)\}$; on $S_*$, every $d \in D_{\mathrm{new}}(a_*/p, p)$ has $d + 1$ composite for every $p \in S_*$.
- **`ML-LEM-008` [Demostrado — reducción potencialmente original]:** Fixing any single $p_0 \in S_3 = \{2, 3, 5, 7, 13\}$ (e.g. $p_0 = 3$), ruling out $B_{p_0}(b) = \varnothing$ on $W(b^2) = \{p_0\}$ rules out all Pomerance integers.
- **`ML-LEM-009` [Demostrado — reformulación (Pomerance 1974 + Pomerance–Wagstaff 2021)]:** $W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a \iff (a \in \mathcal{D} \land \varphi(a^2) \in S_{\lambda(a)})$.

## Open Hypotheses (`ML-HYP`)

- **`ML-HYP-001` [Hipótesis abierta — suficiente para descartar Pomerance por `ML-LEM-006(1)`]:** $F(n) = 1 \iff n \in \{1, 2, 4\}$ (restricted form: $F(a^2) \ge 2$ for all squarefree $a > 2$).  
  *Evidence (`ML-EXP-003`):* Verified across `8,046,904` rows (A, B, C v2) + `76,245` safe-prime triples up to $n \approx 6\times 10^{18}$ + `78,497` values $2p$ ($p < 10^6$) + all `63` Fermat subsets.
- **`ML-HYP-002c` [Hipótesis abierta — refinamiento tras `ML-FAIL-004`, suficiente por `ML-LEM-008`]:** For $p_0 = 3$ and every squarefree $b$ with $3 \nmid b$, $F((3b)^2) \ge F(b^2) + 1$ (weak form sufficient for Pomerance: $W(b^2) = \{3\} \implies B_3(b) \neq \varnothing$).  
  *Evidence (`ML-EXP-002` + `ML-EXP-003`):* **0 decreases and 0 stagnations** (`min_delta = +1`) across **759,910 pairs** for $p_0 = 3$ (and 0 decreases in all 3,996,745 complete absorbed-witness checks of `EXP-003-B`).
- **`ML-HYP-003` [Observación experimental / hipótesis abierta — NO demostrada]:** Finite-data lower-envelope bounds such as $F(a^2) \ge 6.28\,\tau_{\mathrm{even}}(\varphi(a^2))^{1.3924}/(\log(a^2)+1)^{2.1142}$ and $5.6071\,\tau_{\mathrm{even}}(\varphi)^{4/3}/(\log(a^2)+1)^2$ hold with 0 violations in Dataset B (`3.04M`) and Dataset C (`7,271`); asymptotic validity as $a \to \infty$ remains open.
- **`ML-HYP-004` [Hipótesis abierta]:** $E(n) = 0 \iff n = 2 \prod_{i=0}^{k} F_i$ (converse of `ML-LEM-004`; verified up to $n \le 5\times 10^6$).

## Refuted Hypotheses (`ML-FAIL`)

- **`ML-FAIL-001` [Refutada]:** $F(a^2) \ge \omega(a)$ fails for **47 integers** in $a \le 5\times 10^6$ (all $\omega = 3, F = 2, \tau(\varphi) = 64$, smallest $a = 442{,}082 = 2\cdot 47\cdot 4703$).
- **`ML-FAIL-002` [Refutada]:** Multiplying odd squarefree $a$ by $p = 2$ decreases $F(a^2)$ by $-1$ in **25,495** of 1,013,217 pairs (smallest $a = 17$, $F: 4 \to 3$).
- **`ML-FAIL-003` [Refutada — era `ML-HYP-002`]:** $F((ap)^2) \ge F(a^2) + 1$ for all odd $p \nmid a$ fails with $\Delta = 0$ at $p = 5$ ($a = 642{,}001$, $F = 27$) and $p = 4703$ ($a = 94$, $F = 2$).
- **`ML-FAIL-004` [Refutada — era `ML-HYP-002b` parte 1]:** *«For every squarefree $a \ge 1$ and every odd prime $p \nmid a$, $F((ap)^2) \ge F(a^2)$.»*  
  *Refutation (`EXP-003-B`, SymPy-verified):* **29 exact decreases** ($\Delta = -1$, $B_p(a) = \varnothing$) in exhaustive search $a \le 150{,}000$ (plus 28 in adversarial scan). Smallest counterexamples (Cunningham-chain absorption $q \mapsto 2q+1$):
  - **$a = 2693$, $p = 5387 = 2\cdot 2693 + 1$:** $W(2693^2) = \{2, 3, 5, 5387\}$ ($F = 4$) $\to$ $W((2693\cdot 5387)^2) = \{2, 3, 5\}$ ($F = 3$, $\Delta = -1$).
  - **$a = 2878 = 2\cdot 1439$, $p = 2879 = 2\cdot 1439 + 1$:** $W = \{3, 5, 2879\}$ ($F = 3$) $\to$ $\{3, 5\}$ ($F = 2$, $\Delta = -1$).
  - **$a = 4126 = 2\cdot 2063$, $p = 4127 = 2\cdot 2063 + 1$:** $W = \{3, 5, 4127\}$ ($F = 3$) $\to$ $\{3, 5\}$ ($F = 2$, $\Delta = -1$).
  - **$a = 15586 = 2\cdot 7793$, $p = 1949$:** $F: 6 \to 5$, $\Delta = -1$.
