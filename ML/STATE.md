# STATE.md — PomeranceML Live State

- **Status:** Post-Session 6 Bug-Fix & Audit Synchronization Complete (`ML-EXP-001`..`003` clean).
- **Bugs Fixed (from Astra `auditoria-sesion-6.md`):**
  1. Fixed `ML/rust/src/dataset.rs` (`greedy_closure` no longer clamps to composite `100_000`; runtime primality assertion added); regenerated Dataset C (`25,000` rows, `7,259` complete, **`0` corrupt rows**).
  2. Enforced **strictly disjoint OOD** evaluation in `train_models_v2.py` (`4,811` completely unseen supports; all `2,448` rows overlapping Dataset B removed).
  3. Constrained `M12` LP lower envelope to asymptotically admissible exponent $\beta \le 1$ ($3.3686\,\tau_{\mathrm{even}}(\varphi)/(\log n + 1)^{1.3964}$, `0` violations in 3.04M B and 4,811 disjoint C), retiring the asymptotically impossible $\beta > 1$ envelopes (`ML-FAIL-007`).
  4. Corrected documentation erratas ($M(S_3) = 1{,}572{,}480$ in `CONSTRUCTIVE_CHAINS.md`; $F(3^2) = 2$ in `EXPERIMENT_003.md`).
- **Complete Clean Exact Evaluations:** **8,046,892** main dataset rows (`600/600` SymPy, `0` structural errors) + `3,996,745` complete odd-prime absorption checks + `154,805` targeted $F(a^2)=1$ checks.
- **Astra Lean 4 Integration:** **119 audited Lean 4 theorems** (`24` new in Session 6 from `PomeranceML`, 0 `sorry`, 0 custom axioms), including `LEM-036` ($F(n) \ge 2$ for $\le 3$ squared primes), `LEM-037` ($F(a^2) \ge 3$ for $6 \mid a, \omega(a) \le 6$), and `MLPredecessor.lean` (`HYP-005` $\implies$ no Pomerance integers).
- **Top Priority Next Directions:** `HYP-005` (`STR-008`) and restricted singleton absorption `ML-OP-02` ($W(b^2) = \{3\} \implies B_3(b) \neq \varnothing$).
