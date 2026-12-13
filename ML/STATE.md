# STATE.md — PomeranceML Live State

- **Active Experiment:** `ML-EXP-002` — Completed (5× data expansion to **8,046,904** exact evaluations, 12 ML models + LP lower-envelope bound, 12 mini-properties, Notebook 13, updated LaTeX paper).
- **Complete Exact Evaluations:** **8,046,904** integers (`5,000,000` Dataset A + `3,039,633` Dataset B up to $n = 2.5 \times 10^{13}$ + `7,271` complete Dataset C v2 incl. adversarial safe-prime & low-mod12 families).
- **SymPy Cross-Validation:** **600/600 exact matches** (`0` mismatches).
- **Pomerance Integers Found:** **0** ($F(n) \ge 1$ everywhere).
- **Proven Lemmas Ready for Lean 4 (Astra):**
  - `ML-LEM-001`: $W(a^2) \setminus \{p\} \subseteq W((ap)^2)$ for squarefree $a$, $p \nmid a$.
  - `ML-LEM-002`: $W(n) \subseteq W(pn)$ for powerful $n$, $p \mid n$ (`0/4,496` violations).
  - `ML-LEM-003`: Unconditional prime-prefix closure up to $r < 100{,}000$ ($9{,}592$ primes, $0$ breaks $\implies$ any Pomerance integer exceeds $10^{86{,}585}$).
  - `ML-LEM-004`: Exact Fermat-prime zero-external-witness lemma: $E(2\prod_{i=0}^k F_i) = 0$ for all $k \in \{-1, 0, 1, 2, 3, 4\}$ (verified on $n_4 = 8{,}589{,}934{,}590$).
- **Open Hypotheses (`ML-HYP`):** `ML-HYP-001` ($F(n) = 1 \iff n \in \{1, 2, 4\}$), `ML-HYP-002b` (non-decreasing $F((ap)^2) \ge F(a^2)$ for odd $p \nmid a$ and strict $+1$ for $p = 3$), `ML-HYP-003` (lower-envelope bound in $\tau_{\text{even}}(\varphi)$ and $\log n$), `ML-HYP-004` (converse of `ML-LEM-004`).
- **Refutations Logged (`ML-FAIL`):** `ML-FAIL-001` ($F(a^2) \ge \omega(a)$, 47 violations), `ML-FAIL-002` ($p = 2$ monotonicity, 25,495 decreases), `ML-FAIL-003` (unrestricted $F((ap)^2) \ge F(a^2)+1$ for odd $p$, refuted by $p = 5$ at $a = 642{,}001$ and $p = 4703$ at $a = 94$).
