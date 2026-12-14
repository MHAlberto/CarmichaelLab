# HYPOTHESES.md — Lemmas, Open Hypotheses, and Refutations (`ML-LEM`, `ML-HYP`, `ML-FAIL`)

*Synchronized with Astra Session 6 Lean 4 audit (`research/proofs/auditoria-sesion-6.md`, 119 audited theorems, 0 `sorry`).*

## Proven Lemmas (Prose + Astra Lean 4 Formalizations)

- **`ML-LEM-001` & `ML-LEM-002` [Formalized in Lean 4 by Astra — `LEM-030`]:** Prime-addition lower bound $W(a^2)\setminus\{p\} \subseteq W((ap)^2)$ and powerful monotonicity $W(n) \subseteq W(pn)$ (strengthened by Astra: $p^2 \mid n$ alone suffices!).
- **`ML-LEM-003` [Verified computationally — Pomerance 1974 method]:** $(r-1) \mid \varphi((\prod_{\ell < r}\ell)^2)$ for all $9{,}592$ primes $r < 100{,}000$ ($n > 10^{86{,}585}$).
- **`ML-LEM-004` [Formalized in Lean 4 by Astra — `MLFermat.lean`, `LEM-032`]:** $E(2\prod_{i=0}^k F_i) = 0$ for all five Fermat primes ($k \in \{-1, 0, 1, 2, 3, 4\}$). *(Note: converse refuted in `ML-FAIL-006`!)*
- **`ML-LEM-005` [Proved — M. H. Alberto]:** $W(a^2)\setminus P_k \subseteq W(a_k^2)$ and exact order-invariant identity $C_k = T(S_0 \cup P_k)\setminus S_0$.
- **`ML-LEM-006` [Formalized in Lean 4 by Astra — `LEM-033`, `LEM-034`, `MLSupport.lean`, `MLPredecessor.lean`]:** Deletion Lemma ($W((a_*/p)^2) = \{p\}$, $p(p-1)^2 \mid \varphi(a_*^2)$, $2v_q(p-1) \le v_q(\varphi(a_*^2))$). Directly motivated Astra's **`HYP-005`** (`STR-008`).
- **`ML-LEM-007` & `ML-LEM-008` [Formalized in Lean 4 by Astra — `MLSingleton.lean`]:** Exact Zero-Birth Criterion ($B_p(a) = \{d+1 \in \mathbb{P} : d \in D_{\mathrm{new}}(a, p)\}$) and Single-Prime Absorption Sufficiency.
- **`ML-LEM-009` [Proved — Pomerance 1974 + Pomerance–Wagstaff 2021]:** $W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a \iff (a \in \mathcal{D} \land \varphi(a^2) \in S_{\lambda(a)})$.
- **Astra Session 6 Formal Theorems derived from `PomeranceML`:**
  - **`LEM-036` (`MLProjection.lean`):** Every $n > 4$ with at most 3 distinct primes whose square divides $n$ satisfies $F(n) \ge 2$ (proves `EXP-003-C` safe-prime triples & $2p$ for all infinitely many cases!).
  - **`LEM-037` (`MLSix.lean`):** If $6 \mid a$ and $\omega(a) \le 6$, then $F(a^2) \ge 3$ (proves why all 1,999 Bernoulli denominators in `EXP-003-E` had $F \ge 3$).
  - **Equivalence Theorem (`MLProjection.lean`):** $(F(n) = 1 \iff n \in \{1, 2, 4\}) \iff (\forall a > 2 \text{ sqfree},\ F(a^2) \ge 2)$.

## Active Open Hypotheses (`ML-HYP` & Astra `HYP-005`)

- **`HYP-005` [Priority Open Problem — Astra `STR-008`, Lean-verified sufficiency in `MLPredecessor.lean`]:** For every odd prime $q$ and integer $a \ge 2$, setting $Q = q^a$, there exists a single prime $p$ such that $p - 1 \mid \operatorname{lcm}(1, \dots, Q - 1)$ and $Q \mid (p - 1)^2$ ($v_q(p - 1) \ge \lceil a/2 \rceil$). Proving `HYP-005` universally rules out all Pomerance integers.
- **`ML-HYP-001` [Open — partially proved by `LEM-036` for $\le 3$ squared primes]:** $F(n) = 1 \iff n \in \{1, 2, 4\}$ (equivalently $F(a^2) \ge 2$ for all squarefree $a > 2$).
- **`ML-OP-02` [Open — restricted singleton version of `ML-HYP-002c`]:** For every squarefree $b > 2$ with $W(b^2) = \{3\}$ (unique witness), $B_3(b) \neq \varnothing$. *(General non-singleton form refuted in `ML-FAIL-005`!)*
- **`ML-HYP-003b` [Strictly empirical finite-data envelope with admissible exponent $\le 1$]:** Only envelopes with exponent $\le 1$ on $\tau_{\mathrm{even}}(\varphi)$ are asymptotically admissible (since $F(n) \le \tau(\varphi(n))$); see re-trained `M12` in `RESULTS.md`.

## Refuted Hypotheses (`ML-FAIL-001` .. `ML-FAIL-007`)

- **`ML-FAIL-001` [Refuted — `EXP-001/002`]:** $F(a^2) \ge \omega(a)$ fails for 47 integers in $a \le 5\times 10^6$ (smallest $a = 442{,}082 = 2\cdot 47\cdot 4703$, $\omega = 3, F = 2$).
- **`ML-FAIL-002` [Refuted — `EXP-001/002`]:** Multiplying odd squarefree $a$ by $p = 2$ decreases $F(a^2)$ by $-1$ in 25,495 pairs (smallest $a = 17$, $F: 4 \to 3$).
- **`ML-FAIL-003` [Refuted — `EXP-002`]:** Strict odd-prime increase $F((ap)^2) \ge F(a^2) + 1$ fails with $\Delta = 0$ at $p = 5$ ($a = 642{,}001$) and $p = 4703$ ($a = 94$).
- **`ML-FAIL-004` [Refuted — `EXP-003-B`]:** General odd-prime non-decreasing monotonicity fails with $\Delta = -1$ via Cunningham-chain absorption (29 exact decreases, smallest $a = 2693, p = 5387 = 2\cdot 2693 + 1$, $F: 4 \to 3$).
- **`ML-FAIL-005` [Refuted in Lean 4 by Astra — `MLDrop.lean`, `FAIL-014`]:** `ML-HYP-002c` (*«for every squarefree $b$ with $3 \nmid b$, $F((3b)^2) \ge F(b^2)$»*) is **FALSE**. Counterexample certified in Lean 4 (Lucas primality + 112 new composite candidates): **$b = 617{,}525{,}530{,}797{,}314 = 2 \cdot 308{,}762{,}765{,}398{,}657$**, where $F((3b)^2) = F(b^2) - 1$. *(Does not refute `ML-OP-02`, since $5, 7 \in W(b^2)$.)*
- **`ML-FAIL-006` [Refuted in Lean 4 by Astra — `MLFermat.lean`, `FAIL-015`]:** `ML-HYP-004` (*«$E(n) = 0 \implies n = 2\prod_{i=0}^k F_i$ squarefree»*) is **FALSE**. Counterexample certified in Lean 4: **$n = 17{,}179{,}869{,}180 = 4 \cdot 3 \cdot 5 \cdot 17 \cdot 257 \cdot 65537$** ($\varphi(n) = 2^{32}$, and $2^{32}+1 = 641 \cdot 6700417$ is composite, so $E(n) = 0$ despite $4 \mid n$).
- **`ML-FAIL-007` [Refuted asymptotically by Astra — `FAIL-016`]:** Every `M12` lower envelope with exponent $\beta > 1$ on $\tau_{\mathrm{even}}(\varphi(n))$ (including `1.3924` and `4/3`) is **asymptotically impossible** as a universal inequality because $F(n) \le \tau(\varphi(n))$ identically.
