# BERNOULLI_CONNECTION.md — von Staudt–Clausen Denominators & Pomerance–Wagstaff Fibers (`EXP-003-E`)

**Date:** 2026-12-13 · **References:** von Staudt–Clausen theorem, `pomerance1974`, `pomerance_wagstaff2021` (`arXiv:2105.13252`) · **Data:** `ML/reports/exp003_def_python.json`

---

## 1. Exact Equivalence with Bernoulli Denominators

For every even integer $m \ge 2$, the theorem of von Staudt and Clausen states that the reduced denominator $D_m$ of the Bernoulli number $B_m = N_m / D_m$ is the squarefree product
$$D_m = \prod_{\substack{p \in \mathbb{P} \\ (p - 1) \mid m}} p = \prod_{p \in T_m} p.$$
Setting $m = \varphi(a^2)$ for any squarefree integer $a \ge 2$ (which is always even since $p(p-1)$ is even for every prime $p$), every prime $p \mid a$ satisfies $(p - 1) \mid \varphi(a^2)$, so $a \mid D_{\varphi(a^2)}$ and:
$$W(a^2) = \operatorname{supp}\!\left(\frac{D_{\varphi(a^2)}}{a}\right), \qquad F(a^2) = \omega\!\left(\frac{D_{\varphi(a^2)}}{a}\right).$$

**Exact Fixed-Point Equivalence (`ML-LEM-009`):**
$$W(a^2) = \varnothing \iff D_{\varphi(a^2)} = a.$$

**Verification example ($a = 6$):** $\varphi(6^2) = \varphi(36) = 12$, $B_{12} = -\frac{691}{2730}$, $D_{12} = 2730 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$, so $D_{12}/6 = 455 = 5 \cdot 7 \cdot 13$, recovering $W(36) = \{5, 7, 13\}$ and $F(36) = 3$.

---

## 2. Structural Bridge to Pomerance & Wagstaff (2021)

Let $\mathcal{D} = \{D_{2k} : k \ge 1\} = \{6, 30, 42, 66, 138, 282, 330, \dots\}$ be the set of all reduced Bernoulli denominators, and for $d \in \mathcal{D}$ let $S_{\lambda(d)} = \{m > 0 \text{ even} : D_m = d\}$ be the fiber of even indices sharing denominator $d$.

By **Proposition 1 of Pomerance & Wagstaff (2021)**, every $d \in \mathcal{D}$ satisfies $D_{\lambda(d)} = d$ and $\min\{m : D_m = d\} = \lambda(d)$, where $\lambda(d) = \operatorname{lcm}_{p \mid d}(p - 1)$ is Carmichael's $\lambda$-function. Therefore:
$$D_{\varphi(a^2)} = a \iff \Bigl(a \in \mathcal{D} \;\text{ and }\; \varphi(a^2) \in S_{\lambda(a)}\Bigr).$$

### Mathematical Significance of the Self-Multiplier $K(a) = \varphi(a^2) / \lambda(a)$
Because $\lambda(a) \mid \varphi(a)$ and $\varphi(a^2) = a\,\varphi(a)$, the ratio
$$K(a) := \frac{\varphi(a^2)}{\lambda(a)} = a \cdot \frac{\varphi(a)}{\lambda(a)}$$
is a **positive integer strictly larger than $a$** whenever $\omega(a) \ge 2$. While Pomerance & Wagstaff (Lemma 1) proved that $S_{\lambda(d)}$ has positive asymptotic density — meaning there exist infinitely many multipliers $m$ with $D_{m\lambda(d)} = D_{\lambda(d)}$ — those admissible multipliers $m$ must avoid every prime factor that creates a new shifted prime $p - 1 \mid m\lambda(d)$. By contrast, $K(a)$ is divisible by **$a$ itself** (all primes of $a$) AND by $\varphi(a)/\lambda(a)$ (amplifying every shared prime power in $p - 1$).

---

## 3. Exact Computational Audit (`EXP-003-E`)

### 3.1 Exhaustive Census of $\mathcal{D} \cap [1, 500{,}000]$
Across all squarefree integers $a \le 500{,}000$:
- Exactly **$1{,}999$ integers** belong to $\mathcal{D}$ ($D_{\lambda(d)} = d$, all multiples of $6$).
- Across all $1{,}999$ Bernoulli denominators $d \le 500{,}000$:
  - **$\min F(d^2) = 3$** (never $0$, $1$, or $2$!), median $F(d^2) = 17.0$, $\max F(d^2) = 520$.
  - The minimum $F(d^2) = 3$ is achieved at $d = 6$ ($K(6) = 6$) and at sparse triples $d = 6p$ with safe-like primes $p \in \{7607, 7727, 13103, 15647, 18059, \dots\}$ where $K(6p) = 12p$.

| $d \in \mathcal{D}$ | Factorization | $\lambda(d)$ | Self-multiplier $K(d) = \varphi(d^2)/\lambda(d)$ | $F(d^2) = \omega(D_{\varphi(d^2)}/d)$ |
| ---: | :--- | ---: | ---: | ---: |
| 6 | $2 \cdot 3$ | 2 | 6 | 3 |
| 30 | $2 \cdot 3 \cdot 5$ | 4 | 60 | 8 |
| 42 | $2 \cdot 3 \cdot 7$ | 6 | 84 | 8 |
| 66 | $2 \cdot 3 \cdot 11$ | 10 | 132 | 12 |
| 510 | $2 \cdot 3 \cdot 5 \cdot 17$ | 16 | 4,080 | 20 |
| 45,642 | $2 \cdot 3 \cdot 7607$ | 7,606 | 91,284 | 3 |

### 3.2 Orbits of the Bernoulli-Denominator Iteration $a_{k+1} = D_{\varphi(a_k^2)}$
Without ever computing Bernoulli numerators (using exact factorization of $\varphi(a_k^2)$ and von Staudt–Clausen divisibility):

| Seed $a_0$ | $a_1 = D_{\varphi(a_0^2)}$ ($\omega_1$, $F_0$) | $a_2 = D_{\varphi(a_1^2)}$ ($\omega_2$, $F_1$) | $\tau(\varphi(a_2^2))$ (next step) |
| ---: | :--- | :--- | :--- |
| $2$ | $6$ ($\omega=2, F=1$) | $2{,}730$ ($\omega=5, F=3$) | $256 \to \omega_3 = 92$ ($a_3 \approx 10^{278.93}$, $\tau \approx 10^{35.83}$) |
| $3$ | $42$ ($\omega=3, F=2$) | $\text{prod}(11\text{ primes}) \approx 10^{13.35}$ ($F=8$) | $299{,}520$ (incomplete cap) |
| $5$ | $330$ ($\omega=4, F=3$) | $\text{prod}(27\text{ primes}) \approx 10^{53.94}$ ($F=23$) | $2.83 \times 10^{12}$ |
| $7$ | $1{,}806$ ($\omega=4, F=3$) | $\text{prod}(39\text{ primes}) \approx 10^{108.50}$ ($F=35$) | $1.14 \times 10^{17}$ |
| $94$ | $1{,}410$ ($\omega=4, F=2$) | $\text{prod}(26\text{ primes}) \approx 10^{57.18}$ ($F=22$) | $5.22 \times 10^{12}$ |

Every orbit tested exhibits **super-exponential explosion** in $\omega(a_k)$ and $\log_{10} a_k$ within 2–3 iterations; the canonical orbit starting at $a_0 = 2$ is identically $a_k = \prod_{p \in S_{k+1}} p$.
