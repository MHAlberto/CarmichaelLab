# Open Problems (`OP`)

## OP-001 — Carmichael's Totient Function Conjecture (Primary Target)
Does there exist $n \in \mathbb{Z}_{>0}$ such that $A(\varphi(n)) = 1$?
- **Status**: Open since 1907/1922. Verified for all $n \le 10^{10^{10}}$ (`ford1998`).

## OP-002 — Non-Existence of Pomerance Integers
Does there exist $n \in \mathbb{Z}_{>0}$ such that for every prime $p$, $(p-1) \mid \varphi(n) \implies p^2 \mid n$?
- **Relation to OP-001**: By `THM-003` (`pomerance1974`), a "yes" answer to OP-002 implies a counterexample to Carmichael's conjecture. Conversely, proving OP-001 necessarily implies a "no" answer to OP-002.
- **Status**: Open. Heuristic prime-distribution models strongly suggest no such $n$ exists, but unconditional proof remains open (`luca_pollack2011`).

## OP-003 — Quantitative Distribution of $V_c(x)$
For fixed $c \ge 2$, what is the exact asymptotic behavior of $V_c(x) / V(x)$ as $x \to \infty$?
- **Reference**: `ford1998`, `ford1999`.

## OP-004 — Extremal Preimage Ratios (Erdős Problem 694)
Understand the growth of $\max_{n \le x} \frac{\max \varphi^{-1}(\varphi(n))}{\min \varphi^{-1}(\varphi(n))}$ and related sparse subsets (`das_eyyunni_patil2019`).

## OP-005 — Bridging Function-Field and Integer Totients
Can structural insights from $\mathbb{F}_q[x]$ (`li_sha2024`), where Carmichael's analogue is better understood, be adapted or contrasted to isolate the exact arithmetic obstruction in $\mathbb{Z}$?
