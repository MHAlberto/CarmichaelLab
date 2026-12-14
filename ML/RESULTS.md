# RESULTS.md — PomeranceML Experimental Findings (`ML-RES`)

## 1. Exact Dataset Generation Summary (`ML-EXP-001` & `ML-EXP-002`)

| Iteration / Dataset | Rows Total | Complete | Incomplete | Rust Time (s) | SymPy Check | $\min F$ | $\max F$ | Pomerance Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `EXP-001` **A** ($1 \le n \le 10^6$) | 1,000,000 | 1,000,000 | 0 | 2.83 | 120/120 | 1 | 86 | 0 |
| `EXP-001` **B** (sqfree $a \le 10^6$) | 607,926 | 607,926 | 0 | 12.76 | 120/120 | 1 | 1,095 | 0 |
| `EXP-001` **C** (10k supports) | 10,000 | 3,507 | 6,493 | 25.28 | 120/120 | 1 | 20,159 | 0 |
| `EXP-002` **A** ($1 \le n \le 5\times 10^6$) | 5,000,000 | 5,000,000 | 0 | 13.08* | 200/200 | 1 | 134 | 0 |
| `EXP-002` **B** (sqfree $a \le 5\times 10^6$, $n \le 2.5\times 10^{13}$) | 3,039,633 | 3,039,633 | 0 | 98.23* | 200/200 | 1 | 1,955 | 0 |
| `EXP-002` **C v2** (25k supports + safe-prime & mod-12 adversarial) | 25,000 | 7,271 | 17,729 | 33.94 | 200/200 | 1 | 20,159 | 0 |

*\*Resumed from `ML-EXP-001` checkpoints. Total exact complete evaluations in `ML-EXP-002`: **8,046,904** (`600/600` SymPy exact matches, `0` mismatches).*

## 2. Expanded 12-Model Benchmarks (`ML-EXP-002`, 82.29s)

Train: $a \le 2.5\text{M}$ ($250\text{k}$ sampled) · Val: $2.5\text{M} < a \le 3.75\text{M}$ ($200\text{k}$) · Test Large: $3.75\text{M} < a \le 5\text{M}$ ($200\text{k}$) · OOD Test: Dataset C v2 ($7{,}271$ incl. adversarial safe-prime and low-mod12 families).

| Model | B-Large $R^2_{\log}$ | B-Large MAE | Low-Tail MAE ($F \le 15$) | OOD(C) $R^2_{\log}$ | OOD(C) $R^2$ |
|---|---:|---:|---:|---:|---:|
| `01_linear_regression` (all 17 feats) | 0.9799 | 14.33 | 1.89 | 0.6319 | — |
| `02_polynomial_deg2` (core 7 feats) | 0.9826 | 9.05 | 1.68 | **0.9844** | 0.6866 |
| `03_decision_tree_d4` | 0.9688 | 19.09 | 2.18 | 0.8578 | 0.0660 |
| `04_random_forest` | 0.9826 | 9.08 | 1.71 | 0.9338 | 0.1942 |
| `05_catboost_shap` | 0.9847 | 8.32 | 1.63 | 0.9406 | 0.2381 |
| `07_symbolic (4-term, tau_raw)` | 0.9756 | 11.12 | 2.14 | 0.9769 | **0.9884** |
| `07_symbolic (3-term, tau_even)` | 0.9684 | 15.06 | 2.45 | 0.9687 | 0.8881 |
| `09_mlp_neural_net` (ceiling check) | **0.9852** | **7.44** | **1.57** | 0.2259 | — |
| `10_lasso_sparse` | 0.9799 | 13.71 | 1.90 | 0.6842 | — |
| `11_gam_spline_regression` | 0.9809 | 11.50 | 1.77 | 0.9256 | 0.1829 |
| `12_exact_lower_envelope_lp` | **0 violations / 3,039,633** | — | — | **0 violations / 7,271** | — |

## 3. Core Experimental Discoveries (`ML-RES-001` .. `ML-RES-008`)

- **`ML-RES-001` (100.00% across 3,046,904 squarefree squares):** $G(a^2) = \text{first\_missing\_prime}(a)$ holds with **0 exceptions** across all `3,039,633` rows of Dataset B ($n \le 2.5 \times 10^{13}$) AND all `7,271` rows of Dataset C v2 (including 675 adversarial safe-prime and 892 low-mod12 supports).
- **`ML-RES-002` (Fermat-prime zero-external-witness pattern — now proved as `ML-LEM-004`):** Across $1 \le n \le 5 \times 10^6$, **only 5 integers** have $E(n) = 0$: $\{2, 6, 30, 510, 131{,}070\}$. `ML-LEM-004` proves $E(n_k) = 0$ for all $k \le 4$ including $n_4 = 8{,}589{,}934{,}590$.
- **`ML-RES-003` (Symbolic scaling law vs. MLP predictive ceiling):** MLP achieves $R^2_{\log} = 0.9852$ in-distribution (only $+0.0096$ above the 4-term symbolic law `0.9756`), confirming near-optimality of the 4-term law, while MLP collapses OOD ($R^2_{\log} = 0.2259$) and the 4-term symbolic law achieves **OOD $R^2 = 0.9884$**.
- **`ML-RES-004` (Parity mechanism confirmed via $\tau_{\text{even}}(\varphi(n))$):** Replacing $\log\tau(\varphi(n))$ with $\log\tau_{\text{even}}(\varphi(n))$ collapses the `phi_omega` regression coefficient from `-0.0989` to `+0.0064` ($\approx 0$), confirming that the negative `phi_omega` term in Iteration 001 was capturing the exact even-divisor parity fraction $v_2(\varphi)/(v_2(\varphi)+1)$.
- **`ML-RES-005` (Adversarial safe-prime lower tail):** Safe-prime supports (`safe_prime_adv`) reduce median $F(a^2)$ in Dataset C from `56.0` (`random_support`) to **`5.0`** (`p05 = 3.0`, `min = 2`), and all **47 violations** of $F(a^2) \ge \omega(a)$ up to $a = 5\times 10^6$ have $\omega(a) = 3, F = 2, \tau(\varphi) = 64$ ($a = 2 p_1 p_2$ with two safe primes).
- **`ML-RES-006` (Exact LP Lower Envelope — `M12`):**
  $$F(n) \;\ge\; 6.2886 \cdot \frac{\tau_{\text{even}}(\varphi(n))^{1.3924}}{(\log n + 1)^{2.1141}}$$
  has **0 violations** across all `3,039,633` rows of Dataset B AND **0 violations** across all `7,271` OOD + adversarial rows of Dataset C v2 (median tightness $F / \text{bound} = 4.75$).
- **`ML-RES-007` (Odd-prime insertion asymmetry):** Across **2,530,000+ odd-prime insertion pairs**, `count_delta_lt_0 = 0` (never decreases), though $\Delta = 0$ stagnation occurs (refuting strict $+1$ in `ML-FAIL-003`, e.g. $p = 5$ at $a = 642{,}001$ and $p = 4703$ at $a = 94$). In contrast, $p = 2$ decreases $F(a^2)$ by $-1$ in **25,495** of 1,013,217 pairs.
- **`ML-RES-008` (Fermat-power-of-2 anomaly):** $a = 2{,}229{,}218 = 2 \cdot 257 \cdot 4337$ minimizes $F(a^2)(\log(a^2)+2)/\tau_{\text{even}}(\varphi(a^2)) = 0.9010$ because $257 = 2^8+1$ injects a huge power of $2$ ($2^{13} \mid \varphi$) whose divisors $2^k+1$ are rarely prime and $257$ itself is already absorbed into $a$.

## 4. Iteration 003 Structural Findings (`ML-EXP-003`, [EXPERIMENT_003.md](EXPERIMENT_003.md))

- **`ML-RES-009` (Cunningham-chain refutation of odd-prime monotonicity — `ML-FAIL-004`):** Targeted absorption search (`EXP-003-B`, `5,861,630` $(a, p)$ pairs tested, `3,996,745` complete) found **29 exhaustive + 28 adversarial decreases ($\Delta = -1$, $B_p(a) = \varnothing$)** for odd $p \in W(a^2)$, smallest $a = 2693, p = 5387 = 2\cdot 2693 + 1$ ($F: 4 \to 3$, SymPy-certified). Meanwhile, $p_0 = 3$ retained **0 decreases and 0 stagnations** across all tests (`ML-HYP-002c`).
- **`ML-RES-010` (Canonical chain $S_4$ exact computation — `EXP-003-A`):** $|S_0|=0, |S_1|=1, |S_2|=2, |S_3|=5, |S_4|=92$ ($\max S_4 = 786{,}241$, skips $23$, $\tau(M(S_4)) \approx 10^{35.83}$, all Pratt-closed).
- **`ML-RES-011` (Prachar's $\omega^*(\varphi(a^2))$ — `EXP-003-D`):** Exact identity $F(a^2) = \omega^*(\varphi(a^2)) - \omega(a)$ verified with `0` errors in `3,039,633` rows; minimum ratio $\omega^*(\varphi(a^2))/\omega(a)$ for $a > 2$ is $5/3 = 1.6667$ ($a = 442{,}082$), rising to $3.50, 9.40, 24.83, 87.86$ for $\omega(a) = 4, 5, 6, 7$.
- **`ML-RES-012` (Bernoulli denominators $\mathcal{D}$ — `EXP-003-E`):** Exactly `1,999` squarefree integers $d \le 500{,}000$ belong to $\mathcal{D}$ ($D_{\lambda(d)} = d$), and all satisfy $F(d^2) \ge 3$ (median `17.0`).
- **`ML-RES-013` ($99.935\%$ Pratt + Deletion-Valuation filtration — `EXP-003-F`):** Out of `3,039,633` squarefree $a \le 5\times 10^6$, only `3,735` (`0.123%`) are Pratt-closed and only **`1,981` (`0.065%`)** survive both Pratt-closure and `ML-LEM-006(4)` ($\min F = 3$ at $a = 6$, $\min F = 6$ for $\omega = 3$, $\min F = 17$ for $\omega = 4$).
- **`ML-RES-014` (`M12` Rounding Audit — `EXP-003-F`):** Naive 4-decimal rounding of `M12` produced `2` violations in Dataset B (`min_margin_log = -1.76e-5` at $a = 2{,}229{,}218$); conservative rounding (`C = 6.28, b1 = 1.3924, b2 = -2.1142`) and rational-exponent envelope $5.6071\,\tau_{\mathrm{even}}(\varphi)^{4/3}/(\log n + 1)^2$ both achieve **0 violations in B (`3.04M`) and C (`7,271`)** *(strictly empirical finite-data envelopes, NOT proved inequalities)*.
