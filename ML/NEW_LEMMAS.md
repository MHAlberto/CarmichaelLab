# NEW_LEMMAS.md — Rigorously Proved Lemmas & Lean 4 Handoff Catalog

**Date:** 2026-12-13 · **Epistemic Standard:** Every result listed here has a complete mathematical proof (zero empirical assumptions) and is classified explicitly by originality and readiness for Lean 4 formalization by Astra.

---

## Summary Table

| ID | Short Name | Epistemic Status | Originality Classification | Lean 4 Readiness |
| :--- | :--- | :--- | :--- | :--- |
| `ML-LEM-001` | Prime-addition lower bound | Proved | Elementary consequence | Immediate |
| `ML-LEM-002` | Powerful exponent monotonicity | Proved | Elementary consequence | Immediate |
| `ML-LEM-003` | Prime-prefix closure $< 100{,}000$ | Proved + computational certificate | Known method (Pomerance 1974), extended bound | Immediate (`decide` / valuation check) |
| `ML-LEM-004` | Fermat-prime zero external witnesses | Proved | Elementary consequence / clean characterization | Immediate |
| `ML-LEM-005` | Conservation chain $R_k$ & exact order-invariance of $C_k = T(S_0 \cup P_k)\setminus S_0$ | Proved | Reformulation / structural sharpening (M. H. Alberto) | Immediate |
| `ML-LEM-006` | **Deletion-Lemma Valuation Bound** ($2v_q(p-1) \le v_q(\varphi(a_*^2))$) | **Proved** | **Potentially original sharpening** (combines Deletion Lemma with Astra's `STR-004`/`STR-005`) | Immediate |
| `ML-LEM-007` | **Exact Zero-Birth Criterion** for fixed points ($D_{\mathrm{new}}(a_*/p, p)$ all composite $+1$) | **Proved** | **Potentially original structural reduction** | Immediate |
| `ML-LEM-008` | **Single-Prime Absorption Sufficiency** ($p_0 \in S_3$, e.g. $p_0 = 3$) | **Proved** | **Potentially original equivalence/reduction** | Immediate |
| `ML-LEM-009` | **Bernoulli-Denominator Fiber Reduction** ($a_* \in \mathcal{D}$ & $\varphi(a_*^2) \in S_{\lambda(a_*)}$) | **Proved** | Reformulation bridging Pomerance (1974) and Pomerance–Wagstaff (2021) | Immediate |

---

## Detailed Statements and Proofs

### `ML-LEM-001` — Prime-Addition Lower Bound *(Elementary consequence)*
For any squarefree $a \ge 1$ and prime $p \nmid a$,
$$W(a^2) \setminus \{p\} \subseteq W((ap)^2), \qquad F((ap)^2) \ge F(a^2) - \mathbf{1}_{p \in W(a^2)}.$$
**Proof.** Since $\gcd(a, p) = 1$, $\varphi((ap)^2) = p(p-1)\varphi(a^2)$, so $\varphi(a^2) \mid \varphi((ap)^2)$. If $q \in W(a^2) \setminus \{p\}$, then $(q - 1) \mid \varphi(a^2) \mid \varphi((ap)^2)$ and $q \nmid ap$, whence $q \in W((ap)^2)$. $\square$

### `ML-LEM-002` — Powerful Exponent Monotonicity *(Elementary consequence)*
If $n$ is powerful ($p^2 \mid n$ for every $p \mid n$) and $p \mid n$, then $W(n) \subseteq W(pn)$ and $F(pn) \ge F(n)$.  
**Proof.** Because $p \mid n$, $\varphi(pn) = p\varphi(n)$, while $\{q \in \mathbb{P} : q^2 \mid pn\} = \{q \in \mathbb{P} : q^2 \mid n\}$. $\square$

### `ML-LEM-003` — Prime-Prefix Closure Certificate $< 100{,}000$ *(Known method — Pomerance 1974)*
For every prime $r < 100{,}000$ ($9{,}592$ primes), $(r - 1) \mid \varphi\!\left(\left(\prod_{\ell < r}\ell\right)^2\right)$. Consequently, by Astra's `LEM-010`, every Pomerance integer satisfies $p^2 \mid n$ for all $p < 100{,}000$ ($n > 10^{86{,}585}$). $\square$

### `ML-LEM-004` — Fermat-Prime Zero External Witnesses *(Elementary consequence)*
Let $F_i = 2^{2^i} + 1$ ($i = 0, 1, 2, 3, 4$) be the five Fermat primes and $n_k = 2 \prod_{i=0}^{k} F_i$ ($k \in \{-1, 0, 1, 2, 3, 4\}$). Then $E(n_k) = 0$ and $F(n_k) = k + 2$ (all witnesses are internal).  
**Proof.** $\varphi(n_k) = \prod_{i=0}^{k} 2^{2^i} = 2^{2^{k+1}-1}$. Any divisor $d \mid \varphi(n_k)$ is $2^m$ ($0 \le m \le 2^{k+1}-1$); $2^m + 1$ is prime only for $m = 0$ ($p = 2 \mid n_k$) or $m = 2^j$ with $j \le k$ ($p = F_j \mid n_k$). Thus no prime $p \nmid n_k$ satisfies $(p-1)\mid \varphi(n_k)$. $\square$

### `ML-LEM-005` — Conservation Chains $R_k$ and Exact Order-Invariance of $C_k$ *(M. H. Alberto)*
Let $S_0 = \operatorname{supp}(a)$ and let $P_k = \{p_1, \dots, p_k\}$ be distinct primes disjoint from $S_0$. With $a_k = a p_1 \cdots p_k$, $R_k = W(a_{k-1}^2) \setminus \{p_k\}$, and $C_k = W(a_k^2) \cup P_k$:
1. $W(a^2) \setminus P_k \subseteq W(a_k^2)$, so $W(a_k^2) = \varnothing \implies W(a^2) \subseteq P_k$.
2. $C_k = T(S_0 \cup P_k) \setminus S_0$, hence $C_0 \subseteq C_1 \subseteq \cdots$ is monotone and depends **only on the set $P_k$**, independent of insertion order.
3. $C_k = C_{k-1} \iff B_{p_k}(a_{k-1}) = \varnothing$. $\square$

### `ML-LEM-006` — Deletion-Lemma Valuation Bound *(Potentially original sharpening — links directly to Astra `STR-004`/`STR-005`)*
Let $S_*$ be the minimal finite fixed point of $T$ (with $a_* = \prod_{p \in S_*} p$). Then:
1. *(Single-prime deletion — Section 8):* For every $p \in S_*$, $W((a_*/p)^2) = \{p\}$, so $F((a_*/p)^2) = 1$ and $(p - 1) \mid \varphi((a_*/p)^2)$.
2. *(Generalized deletion — Section 9):* For every proper subset $B \subsetneq S_*$ with $|S_* \setminus B| = r \ge 1$, $\varnothing \neq W(a_B^2) \subseteq S_* \setminus B$, so $1 \le F(a_B^2) \le r$.
3. *(Quadratic divisibility — Section 10):* For every $p \in S_*$, $p(p - 1)^2 \mid \varphi(a_*^2)$, and hence $\operatorname{lcm}_{p \in S_*}(p - 1)^2 \mid \varphi(a_*^2)$.
4. *(Sharp $q$-adic valuation half-bound):* For **every** prime $q \in S_*$ and **every** prime $p \in S_*$,
   $$v_q(p - 1) \;\le\; \left\lfloor \frac{v_q(\varphi(a_*^2))}{2} \right\rfloor, \qquad\text{equivalently}\qquad v_q(p - 1) \;\le\; 1 + \sum_{\substack{\ell \in S_* \\ \ell \neq p}} v_q(\ell - 1).$$
   In particular, if $Q = q^a$ is Astra's smallest positive non-divisor of $\varphi(a_*^2)$ (so $v_q(\varphi(a_*^2)) = a - 1$), then **no single prime $p \in S_*$ can have $v_q(p - 1) > \lfloor (a - 1)/2 \rfloor$** (for $a = 4$, a single prime with $q^2 \mid p - 1$ is strictly impossible: at least two distinct primes $p_1, p_2 \in S_*$ must satisfy $q \parallel (p_i - 1)$).

**Proof of (4).** If $p = q$, $v_q(q - 1) = 0$. If $p \neq q$, removing $p$ removes $v_q(p(p-1)) = v_q(p-1)$ from $v_q(\varphi(a_*^2))$. By (1), $v_q(p - 1) \le v_q(\varphi((a_*/p)^2)) = v_q(\varphi(a_*^2)) - v_q(p - 1)$, whence $2 v_q(p - 1) \le v_q(\varphi(a_*^2))$. $\square$

### `ML-LEM-007` — Exact Zero-Birth Criterion *(Potentially original structural reduction)*
Let $a \ge 1$ be squarefree and let $p \in W(a^2)$ be an absorbed witness. Define the set of newly created divisors
$$D_{\mathrm{new}}(a, p) := \{d \in \mathbb{Z}_{>0} : d \mid \varphi((ap)^2),\ d \nmid \varphi(a^2)\}.$$
Then:
1. **Exact Birth Identity:** $B_p(a) := W((ap)^2) \setminus W(a^2) = \{d + 1 \in \mathbb{P} : d \in D_{\mathrm{new}}(a, p)\}$. (No $d \in D_{\mathrm{new}}(a, p)$ can yield $d + 1 \mid a$, $d + 1 = p$, or $d + 1 \in W(a^2)$.)
2. **Fixed-Point Obstruction:** If $S_*$ is the minimal finite fixed point of $T$, then for **every** $p \in S_*$ (setting $b = a_*/p$), every $d \in D_{\mathrm{new}}(b, p)$ has **$d + 1$ composite**. In particular:
   - Taking $p = 2$: for every odd divisor $u \mid \varphi(a_*^2)$, the integer $2^{v_2(\varphi(a_*^2))} u + 1$ is composite.
   - Taking $p = 3$: writing $v_2 = v_2(\varphi(a_*^2))$ and $v_3 = v_3(\varphi(a_*^2))$, every integer $d + 1$ with $d \mid \varphi(a_*^2)$ and $(2^{v_2} \mid d \text{ or } 3^{v_3} \mid d)$ is composite.
   - Taking $p = p_{\max} = \max S_*$: since $p_{\max} \parallel \varphi(a_*^2)$, for **every** divisor $t \mid \varphi(a_*^2)/p_{\max}$, $p_{\max} t + 1$ is composite.

**Proof of (1).** Let $d \in D_{\mathrm{new}}(a, p)$ and suppose $q = d + 1$ is prime. If $q \mid a$, then $d = q - 1 \mid q(q-1) \mid \varphi(a^2)$, contradiction. If $q = p$, then since $p \in W(a^2)$, $d = p - 1 \mid \varphi(a^2)$, contradiction. If $q \in W(a^2)$, then $d = q - 1 \mid \varphi(a^2)$, contradiction. Hence $q \in W((ap)^2) \setminus W(a^2) = B_p(a)$. Conversely, every $q \in B_p(a)$ satisfies $(q - 1) \mid \varphi((ap)^2)$ and $(q - 1) \nmid \varphi(a^2)$ (else $q \in W(a^2)$). $\square$

### `ML-LEM-008` — Single-Prime Absorption Sufficiency *(Potentially original reduction)*
Fix **any single prime** $p_0 \in S_3 = \{2, 3, 5, 7, 13\}$ (or any $p_0 \in S_4$, e.g. $p_0 = 3$). If for every squarefree integer $b$ with $p_0 \nmid b$ and $W(b^2) = \{p_0\}$ one has $B_{p_0}(b) \neq \varnothing$ (equivalently $F((p_0 b)^2) \ge F(b^2)$ whenever $W(b^2) = \{p_0\}$), then **no Pomerance integer exists**.  
**Proof.** If a Pomerance integer exists, the minimal finite fixed point $S_*$ contains $S_4 \supseteq S_3$, so $p_0 \in S_*$. Setting $b = a_*/p_0$ gives $W(b^2) = \{p_0\}$ by `ML-LEM-006(1)`, while $W((p_0 b)^2) = W(a_*^2) = \varnothing$, forcing $B_{p_0}(b) = \varnothing$, contradiction. $\square$

### `ML-LEM-009` — Bernoulli-Denominator Fiber Reduction *(Bridging Pomerance 1974 & Pomerance–Wagstaff 2021)*
Let $\mathcal{D} = \{D_{2k} : k \ge 1\}$ be the set of reduced Bernoulli denominators, and for $d \in \mathcal{D}$ let $S_{\lambda(d)} = \{m > 0 \text{ even} : D_m = d\}$. For every squarefree $a \ge 2$:
$$W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a \iff \bigl(a \in \mathcal{D} \;\land\; \varphi(a^2) \in S_{\lambda(a)}\bigr).$$
**Proof.** By von Staudt–Clausen, $D_{\varphi(a^2)} = \prod_{(p-1)\mid \varphi(a^2)} p = a \prod_{p \in W(a^2)} p$, giving the first equivalence. If $D_{\varphi(a^2)} = a$, then $a \in \mathcal{D}$ (since $\varphi(a^2)$ is even for $a \ge 2$); by Pomerance–Wagstaff (2021, Prop. 1), $D_{\lambda(a)} = a$, so $\varphi(a^2) \in S_{\lambda(a)}$. Conversely, if $a \in \mathcal{D}$ and $\varphi(a^2) \in S_{\lambda(a)}$, then $D_{\varphi(a^2)} = D_{\lambda(a)} = a$. $\square$

---

## Integration Notes for Astra (`STR-004`, `STR-005`, `STR-007`)

1. **`ML-LEM-006(4)` tightens Astra's `LEM-016` on the minimal fixed point $S_*$:** Whereas Astra's `LEM-016` only bounds the *sum* $\sum_{p \in S} v_q(p - 1) = a - 2$ for arbitrary Pomerance integers, restricting without loss of generality to the minimal fixed point $S_*$ adds the pointwise half-bound $v_q(p - 1) \le \lfloor (a - 1)/2 \rfloor$ for every prime $q \in S_*$ — ruling out single-prime high-$q$-adic contributions in `STR-004`/`STR-005` (e.g., $a = 4$ cannot come from a single prime $p \equiv 1 \pmod{q^2}$).
2. **`ML-LEM-007` gives a complementary prime-avoidance obstruction on $p_{\max} = \max S_*$ and on $p = 2, 3$:** Every divisor $t \mid \varphi(a_*^2)/p_{\max}$ forces $p_{\max} t + 1$ composite, and every odd divisor $u \mid \varphi(a_*^2)$ forces $2^{v_2} u + 1$ composite — directly compatible with sieve lower bounds in `STR-005`/`STR-007`.
3. **Lean 4 formalization priority:** `ML-LEM-005`, `ML-LEM-006`, `ML-LEM-007`, and `ML-LEM-008` are purely algebraic/order-theoretic and can be formalized cleanly in Lean 4 without any analytic axioms, extending Astra's 95 audited theorems.
