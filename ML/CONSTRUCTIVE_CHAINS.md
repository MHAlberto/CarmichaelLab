# CONSTRUCTIVE_CHAINS.md — Operator $T$, Kleene Canonical Chain $S_k$, and M. H. Alberto's Conservation Chains

**Date:** 2026-12-13 · **Experiment:** `EXP-003-A` (`ML/rust/src/bin/exp003.rs` → `ML/reports/exp003_abc_rust.json`)

---

## 1. Set-Operator Reformulation on Finite Prime Sets

Let $\mathcal{P}_{\mathrm{fin}}(\mathbb{P})$ be the lattice of finite sets of primes ordered by inclusion $\subseteq$. For $S \in \mathcal{P}_{\mathrm{fin}}(\mathbb{P})$, set:
$$a_S = \prod_{p \in S} p, \qquad M(S) = \varphi(a_S^2) = \prod_{p \in S} p(p - 1), \qquad T(S) = \{q \in \mathbb{P} : (q - 1) \mid M(S)\}.$$
*(Convention: $a_\varnothing = 1$, $M(\varnothing) = 1$, so $T(\varnothing) = \{2\}$.)*

### Exact Order-Theoretic Properties (Demonstrated)
1. **Extensivity:** $S \subseteq T(S)$ for every $S$ (since $p \in S \implies (p - 1) \mid M(S)$).
2. **Monotonicity:** $A \subseteq B \implies M(A) \mid M(B) \implies T(A) \subseteq T(B)$.
3. **Obstruction Identity:** $W(a_S^2) = T(S) \setminus S$, and hence
   $$W(a_S^2) = \varnothing \iff T(S) = S \quad (\text{a finite fixed point of } T).$$
4. **Non-idempotence:** $T$ is **not** idempotent: $T(\{2\}) = \{2, 3\} \subsetneq \{2, 3, 5, 7, 13\} = T(T(\{2\}))$. Its closure operator is the countable union $\overline{S} = \bigcup_{k \ge 0} T^k(S)$, which is finite if and only if $T^k(S) = T^{k+1}(S)$ for some $k \ge 0$.

---

## 2. M. H. Alberto's Conservation Chains ($R_k$ and $C_k$)

Starting from a squarefree integer $a_0 = a$ with prime support $S_0 = \operatorname{supp}(a)$ and inserting distinct new primes $p_1, \dots, p_k \notin S_0$ ($a_k = a_{k-1} p_k$), define:
$$R_k = W(a_{k-1}^2) \setminus \{p_k\}, \qquad C_k = W(a_k^2) \cup \{p_1, \dots, p_k\}, \qquad P_k = \{p_1, \dots, p_k\}.$$

### Structural Theorems on $R_k$ and $C_k$ (Demonstrated)
- **Successive Conservation (`ML-LEM-005a`):** By induction on `ML-LEM-001`, $R_k \subseteq W(a_k^2)$ and $R_k \setminus \{p_{k+1}\} \subseteq R_{k+1}$, giving
  $$W(a^2) \setminus P_k \subseteq W((a p_1 \cdots p_k)^2).$$
  In particular, $W((a p_1 \cdots p_k)^2) = \varnothing \implies W(a^2) \subseteq P_k$: every initial obstruction is a **forced prime factor** of any Pomerance extension of $a$.
- **Exact Closed Form & Order Invariance of $C_k$ (`ML-LEM-005b`):** Since $P_k \cap S_0 = \varnothing$ and $W(a_k^2) = T(S_0 \cup P_k) \setminus (S_0 \cup P_k)$, we have the **exact set identity**:
  $$C_k = \bigl(T(S_0 \cup P_k) \setminus (S_0 \cup P_k)\bigr) \cup P_k = T(S_0 \cup P_k) \setminus S_0.$$
  **Consequences:**
  1. **Monotonicity:** $C_0 \subseteq C_1 \subseteq C_2 \subseteq \cdots$ follows immediately from monotonicity of $T$.
  2. **Order Invariance:** $C_k$ depends **only on the unordered set** $P_k = \{p_1, \dots, p_k\}$ (and $S_0$), **not** on the order in which $p_1, \dots, p_k$ are inserted!
  3. **Exact Stabilization Criterion:** $C_k = C_{k-1} \iff T(S_0 \cup P_k) = T(S_0 \cup P_{k-1}) \iff B_{p_k}(a_{k-1}) = \varnothing$ (zero newly born witnesses!). Notice that $C_k$ is **NOT** strictly increasing in general: our `EXP-003-B` refutation (`ML-FAIL-004`) produces exact cases where $C_k = C_{k-1}$ (e.g., $S_0 = \{2693\}$, $p_1 = 5387$: $C_0 = \{2, 3, 5, 5387\} = C_1$!).
  4. **Cardinality Potential:** $|C_k| = |W(a_k^2)| + k = F(a_k^2) + k$. Thus reaching $F(a_k^2) = 0$ is equivalent to achieving $|C_k| = k$, i.e., $C_k = P_k$.

---

## 3. Canonical Kleene Chain $S_k$ (`EXP-003-A`)

Define $S_0 = \varnothing$ and $S_{k+1} = T(S_k)$. By Knaster–Tarski / Kleene induction:
- If any finite fixed point $S_*$ exists, then $S_k \subseteq S_*$ for all $k \ge 0$.
- **Exact Equivalence:** $\exists$ squarefree $a$ with $W(a^2) = \varnothing \iff \exists k \ge 0$ with $S_k = S_{k+1}$.
- **Pratt-Closure of $S_k$ (Inductive Proof):** If $p \in S_k = T(S_{k-1})$ and $q \mid (p-1)$ is prime, then $q \mid M(S_{k-1}) = \prod_{\ell \in S_{k-1}} \ell(\ell - 1)$, so either $q = \ell \in S_{k-1}$ or $q \mid (\ell - 1)$ for some $\ell \in S_{k-1}$ (giving $q \in S_{k-1}$ by induction). Hence $q \in S_{k-1} \subseteq S_k$. Consequently, the minimal fixed point $S_* = \bigcup_k S_k$ (if finite) satisfies $\operatorname{rad}(\varphi(a_*)) \mid a_*$ and $\operatorname{rad}(\varphi(a_*^2)) = a_*$. *(Caveat: this proof applies specifically to the canonical minimal fixed point $S_*$, not automatically to arbitrary fixed points $S$.)*

### Exact Computational Profile of $S_0, S_1, S_2, S_3, S_4$ (`EXP-003-A`)

| Step $k$ | $|S_k|$ | $\max S_k$ | $\tau(M(S_k))$ | Pratt-closed? | Top prime-power valuations in $M(S_k)$ |
| :---: | ---: | ---: | :---: | :---: | :--- |
| $0$ | 0 | — | $1$ | Yes | — |
| $1$ | 1 | $2$ | $2$ | Yes | $2^1$ |
| $2$ | 2 | $3$ | $6$ | Yes | $2^2, 3^1$ |
| $3$ | 5 | $13$ | $256$ | Yes | $2^7, 3^3, 5^1, 7^1, 13^1$ |
| $4$ | **92** | **$786{,}241$** | **$\approx 10^{35.83}$** | **Yes** | $2^{318}, 3^{142}, 7^{48}, 5^{47}, 13^{40}, 11^1, 17^1, \dots$ |

**Key structural observation on $S_4$:**
- Notice the **missing prime gap already inside $S_4$**: $S_4$ contains $2, 3, 5, 7, 11, 13, 17, 19$, **skips $23$** (because $23 - 1 = 2 \cdot 11$ and $11 \notin S_3$, so $11 \nmid M(S_3) = 1{,}572{,}480$!), and then includes $29, 31, 37, 41, 43, \dots, 786{,}241$!
- Then at step $S_5 = T(S_4)$, since $11 \in S_4$, $22 \mid M(S_4)$ forces **$23 \in S_5$**!
- Even more dramatically, $M(S_4)$ already has $v_2 = 318$, $v_3 = 142$, $v_7 = 48$, $v_5 = 47$, $v_{13} = 40$, and $87$ additional primes at exponent $1$, yielding $\tau(M(S_4)) \approx 6.8 \times 10^{35}$ divisors!

---

## 4. Conservation-Chain Experiments (`EXP-003-A`, `min_witness` vs. `max_witness`)

Selected trajectories from `ML/reports/exp003_abc_rust.json`:

| Seed $S_0$ | Strategy | Step 1 ($p_1, |W_1|, |C_1|$) | Step 2 | Step 3 | Step 4 | Step 5 | Step 6 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $\{2\}$ | `min_witness` | $3 \to (3, 4)$ | $5 \to (8, 10)$ | $7 \to (27, 30)$ | $11 \to (83, 87)$ | $13 \to (271, 276)$ | $17 \to (667, 673)$ |
| $\{2, 47, 4703\}$ | `min_witness` | $3 \to (18, 19)$ | $5 \to (62, 64)$ | $7 \to (272, 275)$ | $11 \to (861, 865)$ | $13 \to (2734, 2739)$ | — |
| $\{2, 3, 7, 43\}$ | `min_witness` | $5 \to (104, 105)$ | $11 \to (310, 312)$ | $13 \to (893, 896)$ | $17 \to (2265, 2269)$ | $19 \to (6125, 6130)$ | $23 \to (17608, 17614)$ |
| $\{2, 3\}$ | `max_witness` | $13 \to (12, 13)$ | $1873 \to (63, 65)$ | *(overflow $>2^{64}$)* | — | — | — |

Even starting from our hardest adversarial safe-prime enemy $\{2, 47, 4703\}$ ($F = 2$), absorbing the smallest witness $p_1 = 3$ immediately detonates $|W|$ from $2 \to 18 \to 62 \to 272 \to 861 \to 2{,}734$!
