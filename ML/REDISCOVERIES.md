# REDISCOVERIES.md — Epistemic & Originality Audit of All Project Findings

**Date:** 2026-12-13 · **Purpose:** Strictly separate known literature results, reformulations, elementary consequences, and genuinely candidate-original findings to prevent false novelty claims.

---

## Classification Matrix

| Project Result / Observation | Classification | Exact Literature / Mathematical Lineage |
| :--- | :--- | :--- |
| **`ML-RES-001`:** $G(a^2) = \min\{p \in \mathbb{P} : p \nmid a\}$ (verified 100% across 3,046,904 cases) | **Known in the literature (equivalent)** | Equivalent as a universal claim to **Pomerance (1974)**'s auxiliary divisibility conjecture $(p_k - 1) \mid \prod_{i<k} p_i(p_i-1)$ (also Astra's `HYP-001` via `LEM-010`). **Not a new conjecture.** |
| **`ML-LEM-003`:** $(r-1) \mid \varphi((\prod_{\ell < r}\ell)^2)$ for all $r < 100{,}000$ | **Known method, finite verification** | Same divisibility condition as **Pomerance (1974)**; parallels the small-modulus verifications in **Barthel–Müller (2022)** ($q \le 45{,}000$). |
| **Pratt-closure of $S_*$:** $p \in S_* \land q \mid (p-1) \implies q \in S_*$ | **Known class of prime sets (reformulated for $S_*$)** | Exact condition (1.1) of **Kevin Ford (2014)** (`arXiv:1212.3498`, *Pratt trees with missing primes*) and **Carmichael (1922)**. Applying it specifically to the Kleene minimal fixed point $S_*$ of $T$ is a clean reformulation. |
| **Identity $F(a^2) = \omega^*(\varphi(a^2)) - \omega(a)$** | **Exact bridge to known function** | $\omega^*(m)$ is **Karl Prachar (1955)**'s shifted-prime divisor function, recently analyzed by **Fan–Pomerance (2024)**, **Fan (2024)**, and **Fan–Pollack (2025)**. |
| **ML finding that $F(a^2)$ tracks $\tau(\varphi(a^2))$ rather than $\omega(a)$ (`ML-RES-003/004`)** | **Empirical rediscovery of known heuristic + new quantitative law** | **Fan & Pomerance (2024, p. 1)** explicitly note that $\omega^*(m)$ behaves like $\tau(m)$ rather than $\omega(m)$. The specific 4-term log-scaling law and exact $\tau_{\mathrm{even}}(\varphi)$ parity cancellation are new empirical characterizations on the structured image $\{\varphi(a^2)\}$. |
| **Bernoulli equivalence $W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a$ (`ML-LEM-009`)** | **Reformulation of known theorems** | Combines **von Staudt–Clausen**, **Pomerance (1974)**, and **Pomerance–Wagstaff (2021, Prop. 1)** ($T_m$ and $D_{\lambda(d)} = d$). The fiber condition $\varphi(a^2) \in S_{\lambda(a)}$ is a clean structural synthesis. |
| **`ML-LEM-001` & `ML-LEM-002`** (prime-addition lower bound & powerful monotonicity) | **Elementary consequences** | 2-line consequences of multiplicativity of $\varphi$; folklore-level, useful as Lean building blocks rather than standalone publishable theorems. |
| **`ML-LEM-004`** ($E(2\prod_{i=0}^k F_i) = 0$ for Fermat primes) | **Elementary consequence** | Immediate 3-line corollary of $\varphi(F_i) = 2^{2^i}$ and Fermat prime structure; the converse (`ML-HYP-004`) is an open elementary question. |
| **`ML-LEM-005`** (M. H. Alberto's $R_k$, order-invariance of $C_k = T(S_0 \cup P_k) \setminus S_0$) | **Reformulation / structural sharpening** | Clean order-theoretic packaging of Kleene/Knaster–Tarski fixed-point iteration for Pomerance's condition. |
| **`ML-LEM-006(4)`** (Deletion-Lemma half-bound $2v_q(p-1) \le v_q(\varphi(a_*^2))$ for all $p, q \in S_*$) | **Potentially original sharpening (originality undetermined)** | Combines minimality of $S_*$ with $q$-adic valuation accounting; strictly tightens Astra's `LEM-016` on $S_*$ for $a \ge 4$. Needs exhaustive secondary-literature check before claiming priority. |
| **`ML-LEM-007` & `ML-LEM-008`** (Exact Zero-Birth Criterion & Single-Prime Absorption Sufficiency for $p_0 \in S_3$) | **Potentially original reduction (originality undetermined)** | Reduces non-existence of Pomerance integers to ruling out $B_{p_0}(b) = \varnothing$ on $W(b^2) = \{p_0\}$ for a single fixed prime such as $p_0 = 3$. |
| **`ML-FAIL-001`..`007`** (refutations of $F(a^2) \ge \omega(a)$, $p=2$ monotonicity, strict odd $+1$, odd non-decreasing via Cunningham chains $2693 \to 5387$, $p_0=3$ non-singleton via $617{,}525{,}530{,}797{,}314$, Fermat converse via $17{,}179{,}869{,}180$, and $>1$ `M12` exponents) | **New counterexamples & formal refutations (Gemini + Astra Session 6)** | Combined empirical refutations (`EXP-001..003`) and Lean 4 formal refutations by Astra (`MLDrop.lean`, `MLFermat.lean`, `FAIL-016`). |
| **`HYP-005` (Astra `STR-008`, `MLPredecessor.lean`)** | **Potentially original synthesis (Lean-verified sufficiency)** | Born directly from combining `ML-LEM-006` with Astra's `STR-004`/`STR-005`: a single prime $p$ with $p-1 \mid \operatorname{lcm}(1,\dots,q^a-1)$ and $q^a \mid (p-1)^2$ suffices to rule out Pomerance integers. |
| **`ML-HYP-001`** ($F(n) = 1 \iff n \in \{1, 2, 4\}$) | **Potentially original auxiliary conjecture (stronger than non-existence of Pomerance integers!)** | By the Deletion Lemma (`ML-LEM-006(1)`), proving even the restricted version $F(a^2) \ge 2$ for squarefree $a > 2$ immediately rules out all Pomerance integers. |

---

## Key Epistemic Takeaways

1. **No false priority claims:** `ML-RES-001` is Pomerance's 1974 conjecture, Pratt-closure is Ford (2014), $\omega^*$ is Prachar (1955) / Fan–Pomerance (2024), and $D_{2k}$ / $T_m$ is Pomerance–Wagstaff (2021).
2. **Correction to `luca_pollack2011`:** Their $F(n)$ counts solutions to $\varphi(m) = \varphi(n)$ ($A(\varphi(n))$), not $|W(n)|$.
3. **Genuine project value:** The **originality of our work** lies in (a) the exact bridge between the **Deletion Lemma** (`ML-LEM-006`), **Zero-Birth Criterion** (`ML-LEM-007`), **Single-Prime Sufficiency** (`ML-LEM-008`), and Astra's `STR-004`/`STR-005` framework, (b) the **Cunningham-chain refutation** (`ML-FAIL-004`) of odd-prime monotonicity, and (c) the **Lean 4 formalization corpus** (95 audited theorems + ready handoff of `ML-LEM-001..009`).
