# ASTRA_START.md — Quick-Start Briefing for Astra

Welcome to **CarmichaelLab**. The research environment is fully prepared, verified, and ready for mathematical investigation.

## 1. Your Mission

Prove **Carmichael's totient function conjecture**:
$$
\forall n \in \mathbb{Z}_{>0},\ \exists m \in \mathbb{Z}_{>0},\ m \neq n,\ \varphi(m) = \varphi(n).
$$
Equivalently, $A(k) = \#\varphi^{-1}(k) \neq 1$ for all $k \in \mathbb{Z}_{>0}$.

## 2. First 5 Minutes (Context-Efficient Startup)

1. Read `PROBLEM.md` and `STATE.md`.
2. Scan `KNOWLEDGE_INDEX.md` and `FAILED_STRATEGIES.md`.
3. Use `clab-search` to pull only the specific paper excerpts you need (11 open-access PDFs + 18 structured notes are indexed locally).
4. Review `lean/CarmichaelLab/Conjecture.lean` and `lean/CarmichaelLab/KnownResults.lean` to see the formal Lean 4 target.

## 3. Recommended First Mathematical Directions

- **Direct constructive transformations (`TEC-001`)**: Classify totient-preserving factor swaps on $4 \mid n$ and isolate minimal "locked" prime-factor configurations.
- **Unitary-divisor obstruction (`EQV-003` / `TEC-006`)**: For any counterexample $n$, every unitary divisor $d \mid n$ has every alternate preimage $m' \in \varphi^{-1}(\varphi(d)) \setminus \{d\}$ blocked by a prime dividing $n/d$.
- **Pomerance Barrier (`THM-003` / `TEC-004`)**: Every candidate proof must explain why no integer $n$ satisfies $(p-1) \mid \varphi(n) \implies p^2 \mid n$.

## 4. Available Verified Tools

- **Python 3.12 (`uv`)**: `carmichaellab` (`FactoredInt`, exact arithmetic, `sympy`, `gmpy2`, `mpmath`, `networkx`, `pytest`, `hypothesis`).
- **Rust**: `carmichaellab-cli` (fast `u64`/`BigUint` factorization, symbolic `FactoredInt`, parallel `rayon`, deterministic vs probabilistic primality, Pratt certificates).
- **PARI/GP 2.19.1**: `environment/tools/pari/gp64.exe` (GMP kernel, APR-CL primality, ECM/MPQS factorization).
- **Lean 4 + Mathlib (`v4.36.0`)**: `lean/CarmichaelLab/` with precompiled Mathlib cache and `#print axioms` audit.
- **LaTeX (`amsart`)**: `paper/main.tex` ready to populate once rigorous results are proved.

Begin by formulating your initial research plan in `research/strategies/` and updating `STATE.md`.
