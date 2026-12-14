# LITERATURE_REVIEW.md — Mandatory Literature Review & Positioning (`ML-EXP-003`)

**Date:** 2026-12-13 · **Scope:** Integration of the 9 mandatory references (Section 15) with `CarmichaelLab` (`literature/index.json`, now 25 indexed works / 16 downloaded OA PDFs with SHA-256 verification).

---

## 1. Bibliographic Inventory & Access Status

| Ref Key | Authors (Year) | Title | Status | Access in Repo |
| :--- | :--- | :--- | :--- | :--- |
| `pomerance1974` | C. Pomerance (1974) | *On Carmichael's conjecture*, Proc. AMS 43(2), 297–298 | Peer-reviewed | AMS OA (metadata indexed; HTTP 403 to CLI) |
| `prachar1955` | K. Prachar (1955) | *Über die Anzahl der Teiler einer natürlichen Zahl, welche die Form $p-1$ haben*, Monatsh. Math. 59, 91–97 | Peer-reviewed | Paywalled (Springer; DOI `10.1007/BF01302992`, metadata verified) |
| `ford1998` | K. Ford (1998) | *The distribution of totients*, Ramanujan J. 2, 67–151 (`arXiv:1104.3264`) | Peer-reviewed | OA PDF + text (`literature/pdf/1998_ford_distribution_of_totients.pdf`) |
| `ford2014` | K. Ford (2014) | *Sieving very thin sets of primes, and Pratt trees with missing primes*, IMRN 2014(11), 2955–2971 (`arXiv:1212.3498`) | Peer-reviewed | OA PDF + text (`literature/pdf/2014_ford_sieving_very_thin_sets_pratt_trees.pdf`) |
| `pomerance_wagstaff2021` | C. Pomerance & S. S. Wagstaff Jr. (2021) | *The denominators of the Bernoulli numbers*, `arXiv:2105.13252` | Preprint | OA PDF + text (`literature/pdf/2021_pomerance_wagstaff_denominators_bernoulli_numbers.pdf`) |
| `barthel_muller2022` | J. Barthel & V. Müller (2022) | *A conjecture on primes in arithmetic progressions and geometric intervals*, Amer. Math. Monthly 129(10), 979–983 | Peer-reviewed | Paywalled (T&F; DOI `10.1080/00029890.2022.2116250`, metadata verified) |
| `fan_pomerance2024` | K. (S.) Fan & C. Pomerance (2024) | *Shifted-prime divisors*, `arXiv:2401.10427` | Preprint | OA PDF + text (`literature/pdf/2024_fan_pomerance_shifted_prime_divisors.pdf`) |
| `fan2024` | K. (S.) Fan (2025/2024) | *The shifted prime-divisor function over shifted primes*, Ramanujan J. 66 (`arXiv:2406.05217`) | Peer-reviewed | OA PDF + text (`literature/pdf/2024_fan_shifted_prime_divisor_over_shifted_primes.pdf`) |
| `fan_pollack2025` | K. (S.) Fan & P. Pollack (2025) | *The maximal order of the shifted-prime divisor function*, `arXiv:2510.14167` | Preprint | OA PDF + text (`literature/pdf/2025_fan_pollack_maximal_order_shifted_prime_divisor.pdf`) |

*Related repository papers also audited:* `carmichael1907`, `carmichael1922`, `klee1947`, `erdos1958`, `ford1999`, `ford_luca_pomerance2010`, `luca_pollack2011`. *(Correction noted: in `luca_pollack2011`, their function $F(n)$ is the totient multiplicity $A(\varphi(n)) = \#\{m : \varphi(m) = \varphi(n)\}$, NOT our Pomerance obstruction count $|W(n)|$; we keep the two functions strictly distinct.)*

---

## 2. Core Mathematical Connections to `PomeranceML` & Astra

### 2.1 Pomerance (1974) and Barthel–Müller (2022) — The Prefix Divisibility Barrier
- **Pomerance (1974)** established the sufficient condition $\mathcal{P}(n)$: if $(p-1)\mid \varphi(n) \implies p^2 \mid n$, then $A(\varphi(n)) = 1$. He also formulated the auxiliary divisibility conjecture
  $$(p_k - 1) \mid \prod_{i < k} p_i(p_i - 1) \qquad (k \ge 2),$$
  noting that proving it for all $k$ would rule out all Pomerance integers (because the first missing prime $p_k$ of $n$ would satisfy $(p_k - 1) \mid \varphi(n)$, contradicting $p_k^2 \nmid n$).
- **Exact equivalence with our `ML-RES-001`:** The universal statement $G(a^2) = \min\{p \in \mathbb{P} : p \nmid a\}$ for all squarefree $a \ge 1$ is **logically equivalent** to Pomerance's 1974 divisibility conjecture (and Astra's `HYP-001` via `LEM-010`). Thus `ML-RES-001` is a massive finite verification (3,046,904 cases, $0$ exceptions), **not** a new conjecture.
- **Barthel & Müller (2022)** conjecture that every geometric interval $[q^t, q^{t+1}]$ ($q \ge 2, t \ge 1$) contains a prime in every coprime residue class $\bmod q$. They verify it unconditionally for $2 \le q \le 45{,}000$ (all $t \ge 1$) and under ERH for almost all $q$ ($t \ge 2$), explicitly deriving consequences for Pomerance (1974). This parallels Astra's `STR-004`/`STR-005`/`STR-007` (which isolate the smallest non-divisor $Q = q^a$ of $\varphi(n)$ and seek primes $1 + qk$ in polynomial ranges $X = Q^B$).

### 2.2 Kevin Ford (1998, 2014) — Pratt-Closed Prime Sets and Very Thin Sets
- **Ford (1998)** determined the true order of $V(x)$ and proved the record lower bound $n > 10^{10^{10}}$ for any counterexample to Carmichael's conjecture.
- **Ford (2014)** (`arXiv:1212.3498`) studies prime sets $P$ satisfying **condition (1.1)**:
  $$p \in P \implies \forall q \mid (p - 1),\ q \in P \qquad (\text{Pratt-closed prime sets}).$$
  **Theorem 1 (Ford 2014):** If $P$ is Pratt-closed and omits at least one prime $p_0$, then $P(x) \le c\,x^{1-\delta}$ where $c, \delta > 0$ depend only on $p_0$.
- **Direct impact on `PomeranceML`:** Our canonical Kleene chain $S_k$ ($S_0 = \varnothing, S_{k+1} = T(S_k)$) produces **Pratt-closed** sets at every step (`EXP-003-A`), and hence any minimal finite fixed point $S_*$ satisfies Ford's condition (1.1) ($\operatorname{rad}(\varphi(a_*)) \mid a_*$, equivalently $\operatorname{rad}(\varphi(a_*^2)) = a_*$). Ford (2014) already points out on page 2 that Carmichael's forced prime sets $P', P''$ omitting $5$ satisfy (1.1), and links them directly to Pomerance (1974).

### 2.3 Prachar (1955), Fan–Pomerance (2024), Fan (2024), Fan–Pollack (2025) — Shifted-Prime Divisors $\omega^*(m)$
- Let $\omega^*(m) = \#\{p \in \mathbb{P} : (p - 1) \mid m\}$ (Prachar 1955).
- **Exact bridge to our obstruction function:**
  $$F(a^2) = \omega^*(\varphi(a^2)) - \omega(a), \qquad F(n) = \omega^*(\varphi(n)) - \#\{p \in \mathbb{P} : p^2 \mid n\}.$$
- **Why ML discovered $\tau(\varphi(n))$ as the 98.56% driver:** Fan & Pomerance (2024, p. 1) explicitly note that although $\frac{1}{x}\sum_{m \le x} \omega^*(m) = \log\log x + O(1)$ matches $\omega(m)$, **higher moments and extreme values of $\omega^*(m)$ behave like the divisor function $\tau(m)$ rather than $\omega(m)$** (e.g., Prachar 1955, Adleman–Pomerance–Rumely, and Fan–Pollack 2025: $\omega^*(m) > \exp(0.6736\log 2 \cdot \frac{\log m}{\log\log m})$ infinitely often unconditionally, vs. Wigert's $\tau(m) \le m^{(\log 2 + o(1))/\log\log m}$).
- **Epistemic warning:** All results in Prachar (1955), Fan–Pomerance (2024), Fan (2024), and Fan–Pollack (2025) control **moments, averages, or maximal orders** of $\omega^*$. Pomerance's condition $W(a^2) = \varnothing \iff \omega^*(\varphi(a^2)) = \omega(a)$ lives in the **extreme lower tail** of $\omega^*$ restricted to the structured image $\{\varphi(a^2)\}$. Average or maximal-order theorems **cannot** be extrapolated directly to universal lower bounds.

### 2.4 Pomerance & Wagstaff (2021) — Bernoulli Denominators $D_{2k}$ and Index Fibers
- By von Staudt–Clausen, for even $m > 0$, the reduced denominator of $B_m$ is $D_m = \prod_{p \in T_m} p$, where $T_m = \{p \in \mathbb{P} : (p-1) \mid m\}$ (literally identical to our operator $T(S) = T_{M(S)}$!).
- **Proposition 1 (Pomerance–Wagstaff 2021):** Let $\mathcal{D} = \{D_{2k} : k \ge 1\}$. For every $d \in \mathcal{D}$, the minimal index achieving denominator $d$ is $F_d = \lambda(d)$ (Carmichael's $\lambda$-function), and $D_{\lambda(d)} = d$. Moreover, the fiber $S_{\lambda(d)} = \{m > 0 \text{ even} : D_m = d\}$ has positive asymptotic density (Erdős–Wagstaff 1980; Pomerance–Wagstaff Lemma 1).
- **Direct reduction for `PomeranceML`:** For squarefree $a \ge 2$, $W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a$. Therefore, **every squarefree Pomerance root $a$ must belong to $\mathcal{D}$** (hence $6 \mid a$ and $D_{\lambda(a)} = a$), AND the enormous multiplier $m = \varphi(a^2)/\lambda(a) = a \cdot \varphi(a)/\lambda(a)$ must keep $\varphi(a^2)$ inside the same Bernoulli denominator fiber $S_{\lambda(a)}$!
