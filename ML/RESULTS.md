# RESULTS.md — PomeranceML Experimental Findings (`ML-RES`)

*Post-Session 6 clean audit: Dataset C regenerated with 0 composite-support errors; OOD metrics strictly disjoint from Dataset B (`4,811` unseen supports); `M12` constrained to asymptotically admissible exponent $\beta \le 1$.*

## 1. Exact Dataset Generation Summary (`ML-EXP-001` & `ML-EXP-002` clean)

| Iteration / Dataset | Rows Total | Complete | Incomplete | Rust Time (s) | SymPy Check | Support Errors | $\min F$ | $\max F$ | Pomerance Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `EXP-001` **A** ($1 \le n \le 10^6$) | 1,000,000 | 1,000,000 | 0 | 2.83 | 120/120 | 0 | 1 | 86 | 0 |
| `EXP-001` **B** (sqfree $a \le 10^6$) | 607,926 | 607,926 | 0 | 12.76 | 120/120 | 0 | 1 | 1,095 | 0 |
| `EXP-002` **A** ($1 \le n \le 5\times 10^6$) | 5,000,000 | 5,000,000 | 0 | 13.08* | 200/200 | 0 | 1 | 134 | 0 |
| `EXP-002` **B** (sqfree $a \le 5\times 10^6$, $n \le 2.5\times 10^{13}$) | 3,039,633 | 3,039,633 | 0 | 98.23* | 200/200 | 0 | 1 | 1,955 | 0 |
| `EXP-002` **C v2 (repaired)** (25k supports + adversarial) | 25,000 | 7,259 | 17,741 | 37.00 | 200/200 | **0 / 25,000** | 1 | 20,159 | 0 |

*\*Resumed from `ML-EXP-001` checkpoints. Clean total complete exact evaluations: **8,046,892** (`600/600` SymPy exact matches, `0` support/totient errors).*

## 2. Expanded 12-Model Benchmarks (Strictly Disjoint OOD Dataset C, `4,811` Unseen Supports)

Train: $a \le 2.5\text{M}$ ($250\text{k}$ sampled) · Val: $2.5\text{M} < a \le 3.75\text{M}$ ($200\text{k}$) · Test Large: $3.75\text{M} < a \le 5\text{M}$ ($200\text{k}$) · **Strictly Disjoint OOD Test:** Dataset C v2 excluding all `2,448` rows present in Dataset B $\implies$ **`4,811` completely unseen supports**.

| Model | B-Large $R^2_{\log}$ | B-Large MAE | Low-Tail MAE ($F \le 15$) | Disjoint OOD(C) $R^2_{\log}$ | Disjoint OOD(C) $R^2$ |
|---|---:|---:|---:|---:|---:|
| `01_linear_regression` (all 17 feats) | 0.9799 | 14.33 | 1.89 | 0.5615 | — |
| `02_polynomial_deg2` (core 7 feats) | 0.9826 | 9.05 | 1.68 | **0.9841** | 0.6720 |
| `03_decision_tree_d4` | 0.9688 | 19.09 | 2.18 | 0.8416 | 0.0249 |
| `04_random_forest` | 0.9826 | 9.08 | 1.71 | 0.9239 | 0.1575 |
| `05_catboost_shap` | 0.9847 | 8.32 | 1.63 | 0.9306 | 0.2031 |
| `07_symbolic (4-term, tau_raw)` | 0.9756 | 11.12 | 2.14 | 0.9771 | **0.9881** |
| `07_symbolic (3-term, tau_even)` | 0.9684 | 15.06 | 2.45 | 0.9692 | 0.8835 |
| `09_mlp_neural_net` | **0.9852** | **7.44** | **1.57** | 0.0716 | — |
| `10_lasso_sparse` | 0.9799 | 13.71 | 1.90 | 0.6242 | — |
| `11_gam_spline_regression` | 0.9809 | 11.50 | 1.77 | 0.9132 | 0.1456 |
| `12_exact_lower_envelope_lp` ($\beta \le 1$) | **0 violations / 3,039,633** | — | — | **0 violations / 4,811** | — |

## 3. Core Experimental Discoveries (`ML-RES-001` .. `ML-RES-014`, Post-Audit)

- **`ML-RES-001` (Pomerance 1974 prefix coincidence — 100.00%):** $G(a^2) = \text{first\_missing\_prime}(a)$ holds with `0` exceptions across all `3,039,633` rows of Dataset B (largest missing prime $19$) and all `7,259` clean rows of Dataset C (largest missing prime $31$). As noted in Astra's audit, all cases follow from the small verified prefix via `LEM-010`.
- **`ML-RES-002` (Fermat-prime $E(n)=0$):** Only 5 integers in $[1, 5\times 10^6]$ have $E(n)=0$: $\{2, 6, 30, 510, 131{,}070\}$. `ML-LEM-004` proves $E(n_k)=0$ for $k \le 4$; Astra's `MLFermat.lean` (`ML-FAIL-006`) refuted the squarefree-only converse via $n = 17{,}179{,}869{,}180$.
- **`ML-RES-003` (Symbolic scaling law on strictly disjoint OOD):** On the `4,811` completely unseen supports of Dataset C, the 4-term symbolic law achieves **$R^2 = 0.9881$** ($R^2_{\log} = 0.9771$), whereas the neural MLP collapses to $R^2_{\log} = 0.0716$.
- **`ML-RES-004` (Even-divisor identity $\tau_{\text{even}}(\varphi)$):** Replacing $\log\tau(\varphi)$ by $\log\tau_{\text{even}}(\varphi)$ shifts the `phi_omega` regression coefficient from `-0.0989` to `+0.0064`.
- **`ML-RES-005` (Adversarial safe-prime lower tail):** `safe_prime_adv` lowers median $F(a^2)$ to `5.0` (`min = 2`), and all 47 violations of $F(a^2) \ge \omega(a)$ in $a \le 5\times 10^6$ have $a = 2 p_1 p_2$ with two safe primes ($\tau(\varphi) = 64, F = 2$).
- **`ML-RES-006` (Admissible LP Lower Envelope — `M12` repaired per Astra `FAIL-016`):** Constraining the exponent on $\tau_{\mathrm{even}}(\varphi)$ to $\beta \le 1$ (since $F(n) \le \tau(\varphi(n))$ refutes any $\beta > 1$ asymptotically) yields the finite-data envelope
  $$F(n) \;\ge\; 3.3686 \cdot \frac{\tau_{\text{even}}(\varphi(n))}{(\log n + 1)^{1.3964}},$$
  with **`0` violations across all `3,039,633` rows of Dataset B** and **`0` violations across all `4,811` strictly disjoint OOD rows of Dataset C** (median tightness $F/\text{bound} = 7.42$). *(Strictly an empirical finite-data envelope, NOT a proved universal inequality.)*
- **`ML-RES-009` (Cunningham-chain refutation — `ML-FAIL-004`):** `EXP-003-B` (`5,861,630` odd absorption pairs) uncovered 29 exact decreases ($\Delta = -1$), smallest $a = 2693, p = 5387 = 2\cdot 2693 + 1$. Astra subsequently refuted the $p_0 = 3$ non-singleton case in Lean 4 (`ML-FAIL-005`, $a = 617{,}525{,}530{,}797{,}314$).
- **`ML-RES-010`..`013`:** Canonical chain $|S_4| = 92$ ($M(S_3) = 1{,}572{,}480$, $\tau(M(S_4)) \approx 10^{35.83}$); Prachar identity $F(a^2) = \omega^*(\varphi(a^2)) - \omega(a)$ (`0` errors in 3.04M rows); `1,999` Bernoulli denominators $d \le 500{,}000$ all with $F(d^2) \ge 3$ (now formally proved for $\omega \le 6$ by Astra's `LEM-037`!); and `1,981` (`0.065%`) Pratt-closed + deletion-valuation survivors in $a \le 5\times 10^6$.
