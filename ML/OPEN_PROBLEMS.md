# OPEN_PROBLEMS.md — Prioritized Open Mathematical Problems (`PomeranceML` & `CarmichaelLab`)

**Date:** 2026-12-13 · **Scope:** Open problems that survive all adversarial refutations (`ML-FAIL-001`..`004`), explicitly separated from the full Carmichael conjecture.

---

## Tier 1 — Direct Sufficient Conditions to Rule Out Pomerance Integers

### `ML-OP-01` — Restricted Unitary-Obstruction Problem (`ML-HYP-001` restricted)
> **Problem:** Prove that $F(a^2) \ge 2$ for every squarefree integer $a > 2$ (equivalently, $F(n) = 1 \iff n \in \{1, 2, 4\}$).
- **Why it suffices:** By the Deletion Lemma (`ML-LEM-006(1)`), if a minimal finite fixed point $S_*$ of $T$ exists, then for **every** $p \in S_*$ the integer $b = a_*/p > 2$ satisfies $F(b^2) = 1$. Thus proving $F(a^2) \ge 2$ for all squarefree $a > 2$ immediately excludes all Pomerance integers.
- **Evidence:** Verified across `8,046,904` complete evaluations (Datasets A, B, C v2) + `76,245` safe-prime triples up to $n \approx 6 \times 10^{18}$ + `78,497` values $a = 2p$ ($p < 10^6$) + all `63` Fermat-prime subsets (`EXP-003-C`).
- **Obstruction:** Safe-prime triples $a = 2 p_1 p_2$ easily reach $F(a^2) = 2$ (4,066 cases in `EXP-003-C`), showing the margin above $1$ is tight in the low-$\tau(\varphi)$ regime.

### `ML-OP-02` — Singleton Absorption Problem for $p_0 = 3$ (`ML-LEM-008`, survives `ML-FAIL-005`)
> **Problem:** Prove that for every squarefree integer $b > 2$ with $3 \nmid b$ and **$W(b^2) = \{3\}$** (unique witness), we have $B_3(b) \neq \varnothing$.
- **Important update (Astra Session 6 — `MLDrop.lean`):** The stronger non-singleton version (`ML-HYP-002c`: $F((3b)^2) \ge F(b^2)$ for all $3 \nmid b$) was **refuted formally in Lean 4** via $b = 617{,}525{,}530{,}797{,}314 = 2\cdot 308{,}762{,}765{,}398{,}657$ (which has $F((3b)^2) = F(b^2) - 1$, but $5, 7 \in W(b^2)$). The restricted singleton version `ML-OP-02` **remains open** and suffices to rule out all Pomerance integers by `ML-LEM-008`.

### `ML-OP-00` — Astra's `HYP-005` (`STR-008`, Lean-verified sufficiency in `MLPredecessor.lean`)
> **Problem:** For every odd prime $q$ and integer $a \ge 2$ ($Q = q^a$), prove the existence of a single prime $p$ satisfying $p - 1 \mid \operatorname{lcm}(1, \dots, Q - 1)$ and $Q \mid (p - 1)^2$ ($v_q(p - 1) \ge \lceil a/2 \rceil$).
- **Origin:** Direct synthesis of `ML-LEM-006` with Astra's `STR-004`/`STR-005`. Proved in Lean 4 (`MLPredecessor.lean`) to exclude all Pomerance integers.

### `ML-OP-03` — Non-Stabilization of the Canonical Kleene Chain $S_k$
> **Problem:** Identify an invariant or potential function proving $S_k \subsetneq S_{k+1}$ for all $k \ge 0$, where $S_0 = \varnothing$ and $S_{k+1} = T(S_k)$.
- **Equivalent Bernoulli formulation (`ML-LEM-009`):** Prove that the Bernoulli-denominator iteration $a_{k+1} = D_{\varphi(a_k^2)}$ starting from $a_0 = 2$ ($2 \to 6 \to 2730 \to \prod_{p \in S_4} p \to \cdots$) never reaches a fixed point $D_{\varphi(a^2)} = a$, i.e. no $a \in \mathcal{D}$ satisfies $\varphi(a^2) \in S_{\lambda(a)}$.
- **Known constraint:** Every finite $S_*$ must be Pratt-closed (Ford 2014 condition (1.1)), contain all $9{,}592$ primes $< 100{,}000$ (`ML-LEM-003`), satisfy the quadratic valuation half-bound $2v_q(p-1) \le v_q(\varphi(a_*^2))$ for all $p, q \in S_*$ (`ML-LEM-006(4)`), and have every $d \in D_{\mathrm{new}}(a_*/p, p)$ yield a composite $d + 1$ for every $p \in S_*$ (`ML-LEM-007`).

---

## Tier 2 — Analytic & Sieve Bridges to Astra (`STR-004` / `STR-005` / `STR-007`)

### `ML-OP-04` — Exploiting `ML-LEM-006(4)` and `ML-LEM-007` Inside Astra's $Q = q^a$ Strategy
> **Problem:** Incorporate the minimal-fixed-point valuation bound $v_q(p - 1) \le \lfloor (a - 1)/2 \rfloor$ (`ML-LEM-006(4)`) and the zero-birth composite constraints (`ML-LEM-007`) into Astra's `STR-005`/`STR-007` to sharpen the effective threshold $R_*$ or eliminate the dependence on the unknown constants $(\alpha, x_*)$ of Ford–Luca–Pomerance Lemma 2.4.

### `ML-OP-05` — Rigorous Lower-Tail Bounds on Prachar's $\omega^*(\varphi(a^2))$
> **Problem:** Establish unconditional lower bounds on $\omega^*(\varphi(a^2)) - \omega(a)$ for structured inputs $\varphi(a^2)$ (e.g. Pratt-closed $a$ or $a \in \mathcal{D}$). Current literature (`prachar1955`, `fan_pomerance2024`, `fan2024`, `fan_pollack2025`) only controls moments and maximal orders of $\omega^*$.

### `ML-OP-06` — Rigorous Status of Admissible Lower Envelopes ($\beta \le 1$)
> **Problem:** Determine whether any power-law lower bound of the form $F(a^2) \ge c\,\tau_{\mathrm{even}}(\varphi(a^2))^\beta / (\log(a^2)+1)^\gamma$ with **admissible exponent $0 < \beta \le 1$** holds universally. *(Update — Astra `FAIL-016`: all envelopes with $\beta > 1$ are asymptotically impossible because $F(n) \le \tau(\varphi(n))$ identically.)*

---

## Tier 3 — Auxiliary Structural Questions & Full Carmichael Conjecture

### `ML-OP-07` — Classification of $E(n) = 0$ *(updated after Astra `MLFermat.lean` / `ML-FAIL-006`)*
> **Problem:** Classify all $n \ge 1$ with $E(n) = 0$. Astra refuted the squarefree-only converse `ML-HYP-004` via $n = 17{,}179{,}869{,}180 = 4\cdot 3\cdot 5\cdot 17\cdot 257\cdot 65537$ ($\varphi(n) = 2^{32}$, $F_5$ composite) and classified the power-of-2 totient case in `LEM-032`. Whether any $n$ with odd prime factors in $\varphi(n)$ can satisfy $E(n) = 0$ remains open.

### `ML-OP-08` — Non-Pomerance Counterexamples to Carmichael's Conjecture
> **Reminder:** Even a complete proof of `ML-OP-01`, `ML-OP-02`, or `ML-OP-03` resolves **only** Pomerance's sufficient condition ($W(n) = \varnothing$). Proving Carmichael's conjecture in full additionally requires constructing a totient-preserving partner $m \neq n$ ($\varphi(m) = \varphi(n)$) for every integer $n$ with $W(n) \neq \varnothing$ that avoids elementary single-prime swaps (cf. Astra's `LEM-009` and `FAIL-001..004`, e.g. the mixed swap $\varphi(3261636) = \varphi(2355626)$).
