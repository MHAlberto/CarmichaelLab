# Research Roadmap — CarmichaelLab

## Phase 0: Infrastructure & Knowledge Base (Current — Infrastructure Setup)
- [x] System audit (`environment/SYSTEM.md`).
- [x] Repository layout and Git initialization.
- [ ] Exhaustive bibliographic survey, open-access PDF ingestion, text extraction, BibTeX & JSON index.
- [ ] Structured mathematical knowledge base (`knowledge/`).
- [ ] Python math & corpus search environment (`python/`).
- [ ] High-performance Rust arithmetic & CLI suite (`rust/`).
- [ ] Lean 4 + Mathlib project with exact conjecture formalization (`lean/`).
- [ ] SageMath / PARI/GP evaluation and Python tool bridges (`scripts/`).
- [ ] Compilable LaTeX paper template (`paper/`).
- [ ] Astra research protocol (`AGENTS.md`, `STATE.md`, `ASTRA_START.md`, `ENVIRONMENT_REPORT.md`).

## Phase 1: Literature Synthesis & Structural Mapping (Astra)
- Review `PROBLEM.md`, `STATE.md`, `KNOWLEDGE_INDEX.md`, and `LITERATURE_INDEX.md`.
- Analyze known forced-divisor criteria (Carmichael 1922, Klee 1947, Pomerance 1974, Masai–Vallette 1982, Schlafly–Wagon 1994, Ford 1998).
- Map all known totient-preserving transformations and identify structural obstructions preventing closure of a direct proof.

## Phase 2: Strategy Design & Lemma Exploration (Astra)
- Formulate candidate proof strategies in `research/strategies/`.
- Test structural hypotheses on small/medium factorized integers using `python/` and `rust/` (without brute-force counterexample searches).
- Attempt to refute every candidate lemma before investing in a full proof; record refutations in `research/failed_attempts/`.

## Phase 3: Proof Construction & Critical Review (Astra)
- Assemble a complete human-readable mathematical proof (or substantial partial theorem) in `research/proofs/`.
- Conduct independent line-by-line verification of all hypotheses, edge cases, and dependencies.

## Phase 4: Formal Verification in Lean 4 (Astra)
- Formalize every helper lemma and the main theorem in `lean/CarmichaelLab/`.
- Verify zero `sorry` / `admit` / custom axioms via `#print axioms`.

## Phase 5: Manuscript Preparation (Astra)
- Populate `paper/main.tex` and `paper/sections/` in publication-grade English.
- Compile and audit bibliography and cross-references.
