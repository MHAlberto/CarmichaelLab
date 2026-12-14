# STATE.md — PomeranceML Live State

- **Active Experiment:** `ML-EXP-003` — Completed (Structural discovery, mandatory literature integration — 25 papers / 16 OA PDFs, `EXP-003-A..F`, 5 new proved lemmas `ML-LEM-005..009`, refutation `ML-FAIL-004`, rounding audit of `M12`).
- **Complete Exact Evaluations:** **8,046,904** main dataset rows (`600/600` SymPy) + **3,996,745** complete odd-prime witness absorption checks (`EXP-003-B`) + **154,805** targeted $F(a^2)=1$ checks (`EXP-003-C`, up to $n \approx 6\times 10^{18}$).
- **Pomerance Integers Found:** **0** ($F(n) \ge 1$ everywhere).
- **Proven Lemmas Ready for Lean 4 (Astra) — see [NEW_LEMMAS.md](NEW_LEMMAS.md):**
  - `ML-LEM-001`..`004`: prime-addition lower bound, powerful monotonicity, prefix closure $< 100{,}000$ ($n > 10^{86{,}585}$), Fermat-prime $E(n_k)=0$.
  - `ML-LEM-005`: M. H. Alberto's conservation chains $R_k$ and exact order-invariance $C_k = T(S_0 \cup P_k) \setminus S_0$.
  - `ML-LEM-006`: **Deletion-Lemma Valuation Half-Bound** ($2v_q(p-1) \le v_q(\varphi(a_*^2))$ for all $p, q \in S_*$; sharpens Astra `LEM-016` on $S_*$).
  - `ML-LEM-007`: **Exact Zero-Birth Criterion** ($B_p(a) = \{d+1 \in \mathbb{P} : d \in D_{\mathrm{new}}(a, p)\}$).
  - `ML-LEM-008`: **Single-Prime Absorption Sufficiency** (fixing $p_0 = 3$ suffices to rule out Pomerance integers).
  - `ML-LEM-009`: **Bernoulli-Denominator Fiber Reduction** ($W(a^2) = \varnothing \iff a \in \mathcal{D} \land \varphi(a^2) \in S_{\lambda(a)}$).
- **Active Open Hypotheses (`ML-HYP`):** `ML-HYP-001` ($F(n)=1 \iff n \in \{1, 2, 4\}$), `ML-HYP-002c` (strict $+1$ or non-decreasing for $p_0 = 3$, 0 exceptions in 759,910 pairs), `ML-HYP-003` (lower-envelope stability — strictly experimental), `ML-HYP-004` (converse of Fermat $E(n)=0$).
- **Refutations Logged (`ML-FAIL`):** `ML-FAIL-001` ($F(a^2) \ge \omega(a)$, 47 violations), `ML-FAIL-002` ($p=2$ monotonicity, 25,495 decreases), `ML-FAIL-003` (strict odd $+1$, refuted by $p=5, 4703$), **`ML-FAIL-004`** (general odd-prime non-decreasing monotonicity **refuted by 29 exact decreases**, smallest $a = 2693, p = 5387 = 2\cdot 2693 + 1$, Cunningham-chain absorption!).
