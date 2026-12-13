# STATE.md — Compact Live Research State

- **Phase**: Infrastructure Complete — Ready for Astra (Phase 1: Literature Synthesis & Structural Mapping)
- **Conjecture Status**: **OPEN** (no proof attempted during infrastructure phase)
- **Active Strategies**: None yet (`research/strategies/`)
- **Active Hypotheses**: None yet (`research/hypotheses/`)
- **Verified Lean 4 Lemmas**:
  - `CarmichaelConjecture : Prop` (`lean/CarmichaelLab/Conjecture.lean`)
  - `CarmichaelLab.four_dvd_of_counterexample` (`lean/CarmichaelLab/KnownResults.lean`)
- **Key Known Barrier to Watch**:
  - `THM-003` (Pomerance 1974): Any proof of Carmichael's conjecture must in particular rule out integers $n$ satisfying $(p-1) \mid \varphi(n) \implies p^2 \mid n$.
- **Next Recommended Action for Astra**:
  1. Review `KNOWLEDGE_INDEX.md` and `LITERATURE_INDEX.md`.
  2. Propose 2–3 concrete proof strategies in `research/strategies/` (starting with totient-preserving transformations and unitary-divisor obstructions `EQV-003` / `TEC-006`).
  3. Test each strategy against the Pomerance Barrier (`TEC-004`).
