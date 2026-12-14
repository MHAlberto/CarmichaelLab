# EXPERIMENT_003.md — PomeranceML Iteration 003 (`ML-EXP-003`) Complete Technical Report

**Date:** 2026-12-13 · **Engines:** `ML/rust/src/bin/exp003.rs` (19.85 s, 6-core Rayon, deterministic Miller–Rabin $< 2^{64}$) + `ML/python/analysis/exp003_def.py` (16.51 s, over 8.04M Parquet datasets)  
**Raw Outputs:** `ML/reports/exp003_abc_rust.json`, `ML/reports/exp003_def_python.json`

---

## Executive Summary of `ML-EXP-003`

Iteration 003 shifted from pure predictive scaling to **structural mathematical discovery, adversarial refutation, and bibliographic integration**:
1. **Refuted odd-prime non-decreasing monotonicity (`ML-FAIL-004`):** Targeted absorption search (`EXP-003-B`) over **5,861,630** $(a, p)$ pairs with odd $p \in W(a^2)$ discovered **29 exact exhaustive counterexamples** (smallest: $a = 2693$, $p = 5387 = 2\cdot 2693 + 1$, $F: 4 \to 3$, $\Delta = -1$) and revealed the exact **Cunningham-chain absorption mechanism** ($q \mapsto 2q + 1$).
2. **Proved 5 new structural lemmas (`ML-LEM-005`..`009`):** Including the **Deletion-Lemma Valuation Half-Bound** ($2v_q(p-1) \le v_q(\varphi(a_*^2))$), the **Exact Zero-Birth Criterion** ($D_{\mathrm{new}}(a_*/p, p)$ all composite $+1$), **Single-Prime Absorption Sufficiency** (fixing $p_0 = 3$ suffices to rule out Pomerance integers!), and the **Bernoulli-Denominator Fiber Reduction**.
3. **Filtered the search space by $99.935\%$ (`EXP-003-F`):** Out of `3,039,633` squarefree $a \le 5\times 10^6$, only **`3,735`** are Pratt-closed and only **`1,981` (`0.065%`)** survive both Pratt-closure and `ML-LEM-006(4)` — and on those survivors, $\min F(a^2) = 3$ (and $\ge 17$ for $\omega \ge 4$).
4. **Caught a 2-row rounding error in `M12` (`EXP-003-F`):** Rounding `M12` naively to 4 decimals created 2 tiny violations in Dataset B (`min_margin_log = -1.76e-5`), corrected via conservative rounding (`C = 6.28, b1 = 1.3924, b2 = -2.1142` $\implies$ `0` violations in both B and C) and clean rational-exponent envelopes (`4/3, -2`).
5. **Downloaded, hashed, and integrated 7 additional mandatory papers** (total 25 indexed / 16 OA PDFs), properly attributing `ML-RES-001` to Pomerance (1974), Pratt-closure to Ford (2014), $\omega^*$ to Prachar (1955) / Fan–Pomerance (2024), and $D_{2k}$ to Pomerance–Wagstaff (2021).

---

## Sub-Experiment Results

### `EXP-003-A` — Canonical Chain $S_k$ & M. H. Alberto's Conservation Chains
- Exact canonical sets computed up to $S_4$: $|S_0| = 0, |S_1| = 1, |S_2| = 2, |S_3| = 5, |S_4| = 92$ ($\max S_4 = 786{,}241$, $\tau(M(S_4)) \approx 10^{35.83}$, all Pratt-closed).
- Proved exact order-invariance `ML-LEM-005`: $C_k = T(S_0 \cup P_k) \setminus S_0$. See [CONSTRUCTIVE_CHAINS.md](CONSTRUCTIVE_CHAINS.md).

### `EXP-003-B` — Adversarial Odd-Prime Witness Absorption (`p in W(a^2)`)
Using the exact zero-birth reduction `ML-LEM-007` ($B_p(a) = \{d+1 \in \mathbb{P} : d \in D_{\mathrm{new}}(a, p)\}$):
- **Exhaustive scan ($a \le 150{,}000$, all odd $p \in W(a^2)$):** `4,322,854` pairs tested; `3,537,738` complete (`785,116` explicitly flagged incomplete); **`29` exact decreases ($\Delta = -1$, $B_p(a) = \varnothing$)**; **`160` exact stagnations ($\Delta = 0$, $|B_p(a)| = 1$)**.
- **Adversarial scan (Fermat/safe/smooth-shifted supports):** `1,538,776` pairs tested; `459,007` complete; **`28` exact decreases**; **`114` stagnations**.
- **SymPy-certified counterexamples to `ML-HYP-002b` (part 1) $\implies$ `ML-FAIL-004`:**
  - $a = 2693$, $p = 5387 = 2\cdot 2693 + 1$: $W(2693^2) = \{2, 3, 5, 5387\} \to W((2693\cdot 5387)^2) = \{2, 3, 5\}$ ($F: 4 \to 3$, $\Delta = -1$).
  - $a = 2878 = 2\cdot 1439$, $p = 2879 = 2\cdot 1439 + 1$: $W = \{3, 5, 2879\} \to \{3, 5\}$ ($F: 3 \to 2$, $\Delta = -1$).
  - $a = 4126 = 2\cdot 2063$, $p = 4127 = 2\cdot 2063 + 1$: $W = \{3, 5, 4127\} \to \{3, 5\}$ ($F: 3 \to 2$, $\Delta = -1$).
  - $a = 15586 = 2\cdot 7793$, $p = 1949$ ($p - 1 = (7793 - 1)/4$): $F: 6 \to 5$, $\Delta = -1$.
- **Why $p_0 = 3$ still survives (`ML-HYP-002c`):** Across all `3,537,738 + 459,007` complete pairs (plus `759,910` pairs in `ML-EXP-002`), **$p = 3$ never produced a decrease or stagnation** (`min_delta = +1`).

### `EXP-003-C` — Targeted Search for Unitary Values $F(a^2) = 1$
- **Safe-prime triples $a = 2 p_1 p_2$ ($p_1 < p_2 < 50{,}000$, $n \le 6\times 10^{18}$):** `76,245` tested, `76,245` complete, `4,066` achieve $F = 2$, **`0` achieve $F \le 1$**.
- **Semiprimes $a = 2p$ ($p < 10^6$):** `78,497` tested, **`0` achieve $F \le 1$**.
- **All 63 non-empty Fermat-prime subsets of $\{2, 3, 5, 17, 257, 65537\}$:** Only $\{2\}$ achieves $F = 1$ (next smallest: $\{3\}$ with $F(3^2) = 2$, and among even subsets $\{2, 3\}, \{2, 5\}, \{2, 17\}, \{2, 257\}, \{2, 257, 65537\}$ with $F = 3$).
- **Primorials $p_k\#$ ($k = 1..12$):** Complete for $k \le 10$ ($F = 1, 3, 8, 27, 83, 271, 667, 1926, 5383, 16420$); $k = 11, 12$ exceed 64-bit divisors and are explicitly marked incomplete (`false`).

### `EXP-003-D` — Prachar's Shifted-Prime Divisor Function $\omega^*(\varphi(a^2))$
- Exact identity $F(a^2) = \omega^*(\varphi(a^2)) - \omega(a)$ verified with **`0` errors** across all `3,039,633` rows of Dataset B.
- **Generic integers vs. $\varphi(a^2)$:** For generic $m \le 500{,}000$, $\text{mean }\omega^*(m) = 3.57$ (even: $6.15$, matching $\log\log 500\text{k} = 2.57 + O(1)$). On Dataset B ($\varphi(a^2)$), $\text{mean }\omega^*(\varphi(a^2)) = 97.52$, $\text{median} = 51.0$, $\max = 1{,}961$.
- **Extreme lower tail:** Minimum ratio $\omega^*(\varphi(a^2)) / \omega(a)$ for $a > 2$ across all 3.04M rows is **$5/3 = 1.6667$** (achieved by the 47 safe-prime triples $a = 2 p_1 p_2$ starting at $a = 442{,}082$). For $\omega(a) = 4, 5, 6, 7$, the minimum observed ratio rises monotonically: $3.50 \to 9.40 \to 24.83 \to 87.86$.

### `EXP-003-E` — Bernoulli Denominators $D_{\varphi(a^2)}$
See [BERNOULLI_CONNECTION.md](BERNOULLI_CONNECTION.md). Only `1,999` squarefree integers $d \le 500{,}000$ belong to $\mathcal{D}$, and all satisfy $F(d^2) \ge 3$.

### `EXP-003-F` — Symbolic Invariants, `M12` Rounding Audit, and Pratt/Deletion Screening
1. **Rounding Audit of `M12` (Strict Empirical Observation — NOT a Proved Inequality):**
   - Unrounded LP (`C = 6.28861574, b1 = 1.39240432, b2 = -2.11412308`): `0` violations in B (`3,039,633`), `0` in C (`7,271`).
   - Naive 4-decimal rounding (`b0 = 1.8387, b1 = 1.3924, b2 = -2.1141`): **`2` violations in B** (`min_margin_log = -1.76e-5` at $a = 2{,}229{,}218 = 2\cdot 257\cdot 4337$), `0` in C.
   - Conservative rounding (`C = 6.28, b1 = 1.3924, b2 = -2.1142`): **`0` violations in B and `0` in C** (`min_margin_log = +0.00144`).
   - Clean rational-exponent envelope: $F(n) \ge 5.6071\,\tau_{\mathrm{even}}(\varphi(n))^{4/3} / (\log n + 1)^2$ achieves **`0` violations in B and `0` in C** (median tightness `5.02`).
2. **Pratt-Closed + Deletion-Valuation Screening ($a \le 5\times 10^6$):**
   - Total squarefree $a \le 5\times 10^6$: `3,039,633`.
   - Pratt-closed ($\operatorname{rad}(\varphi(a)) \mid a$): **`3,735`** (`0.123%`, $\min F = 3$ for $a > 2$).
   - Pratt-closed **AND** satisfying `ML-LEM-006(4)` ($2v_q(p-1) \le v_q(\varphi(a^2))$): **`1,981`** (`0.065%`; $\min F = 3$ at $a = 6$, $\min F = 6$ for $\omega = 3$ at $a = 4658 = 2\cdot 17\cdot 137$, $\min F = 17$ for $\omega = 4$ at $a = 23290$).
