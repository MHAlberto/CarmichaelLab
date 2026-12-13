# RESULTS.md — PomeranceML Experimental Findings (`ML-RES`)

## 1. Exact Dataset Generation Summary (`ML-EXP-001`)

| Dataset | Rows Total | Complete | Incomplete | Time (s) | SymPy Check | $\min F$ | Median $F$ | $\max F$ | Pomerance Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** ($1 \le n \le 10^6$) | 1,000,000 | 1,000,000 | 0 | 2.83 | 120/120 | 1 | 17.0 | 86 | 0 |
| **B** ($n = a^2$, sqfree $a \le 10^6$) | 607,926 | 607,926 | 0 | 12.76 | 120/120 | 1 | 40.0 | 1,095 | 0 |
| **C** (Specialized supports) | 10,000 | 3,507 | 6,493 | 25.28 | 120/120 | 1 | 181.0 | 20,159 | 0 |

## 2. Model Benchmarks (Magnitude Split on Dataset B + OOD Dataset C)

Train: $a \le 500{,}000$ ($120{,}000$ sampled) · Val: $500{,}000 < a \le 750{,}000$ ($151{,}984$) · Test Large: $750{,}000 < a \le 10^6$ ($151{,}984$) · OOD Test: Dataset C ($3{,}507$).

| Model | B Large $R^2_{\log}$ | B Large MAE | B Low-Tail MAE ($F \le 15$) | OOD(C) $R^2_{\log}$ | OOD(C) $R^2$ |
|---|---:|---:|---:|---:|---:|
| `01_linear_regression` | 0.9761 | 8.15 | 2.05 | 0.9927 | 0.9901 |
| `02_polynomial_deg2` | 0.9827 | 6.20 | 1.67 | **0.9939** | 0.8969 |
| `03_decision_tree_d4` | 0.9648 | 14.67 | 2.19 | 0.6396 | -0.0531 |
| `04_random_forest` | 0.9812 | 7.65 | 1.74 | 0.8185 | 0.0504 |
| `05_catboost_shap` | **0.9829** | 7.16 | **1.66** | 0.8137 | 0.0462 |
| `07_symbolic (3-term)` | 0.9734 | 8.99 | 2.14 | 0.9856 | 0.9834 |
| `07_symbolic (4-term)` | 0.9754 | 8.34 | 2.08 | 0.9898 | **0.9945** |

## 3. Core Experimental Discoveries

- **`ML-RES-001` (Experimental observation — 607,926/607,926 = 100%):** In Dataset B, $G(a^2) = \text{first\_missing\_prime}(a)$ holds with **0 exceptions** across all squarefree $a \le 10^6$ — the direct empirical signature of `LEM-010`/`HYP-001`.
- **`ML-RES-002` (Experimental observation — Dataset A):** Across $1 \le n \le 10^6$, **only 5 integers** have zero external witnesses ($E(n) = 0$): $2, 6, 30, 510, 131{,}070$ — precisely the products of consecutive Fermat primes $2 \prod_{i=0}^k F_i$.
- **`ML-RES-003` (Symbolic scaling law):** $\log F(n) \approx 0.4737 + 1.1237\,\log\tau(\varphi(n)) - 0.7046\,\log(\log n + 1) - 0.0913\,\omega(\varphi(n))$ extrapolates $20\times$ out-of-distribution to Dataset C with $R^2 = 0.9945$.
- **`ML-RES-004` (SHAP & Tree Hierarchy):** $\log\tau(\varphi(n))$ accounts for **98.56%** of Random Forest importance and **1.1062** mean `|SHAP|` in CatBoost ($14\times$ larger than $\log n = 0.0777$).
- **`ML-RES-005` (Low-Tail Anomalies):** Isolation Forest pinpoints $a = 834{,}402$ ($\tau(\varphi)=64$, $F=4$ vs. predicted $10.46$) and the family $a \in \{758{,}154, 764{,}922, \dots\}$ ($6 \mid a, \omega=3, \tau(\varphi)=32, F=3$).
