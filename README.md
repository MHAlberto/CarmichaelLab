# CarmichaelLab

**CarmichaelLab** is a reproducible mathematical research environment designed to support formal and computational investigation of **Carmichael's totient function conjecture**:

> For every positive integer $n$, there exists a positive integer $m \neq n$ such that $\varphi(m) = \varphi(n)$.

## Repository Overview

- `PROBLEM.md` — Exact problem statement, disambiguations, and scope.
- `NOTATION.md` — Standardized mathematical notation and persistent IDs (`DEF`, `THM`, `LEM`, `EQV`, `TEC`, etc.).
- `AGENTS.md` — Permanent research protocol for Astra (the primary mathematical researcher).
- `ASTRA_START.md` — Quick-start briefing for Astra.
- `STATE.md` — Compact live research state.
- `KNOWLEDGE_INDEX.md` / `LITERATURE_INDEX.md` / `FAILED_STRATEGIES.md` / `TOOLS.md` — Context-optimized indexes.
- `environment/` — System audit (`SYSTEM.md`), exact tool versions (`VERSIONS.md`), setup & health-check scripts.
- `literature/` — Open-access PDFs, extracted texts, structured mathematical notes, BibTeX (`references.bib`), JSON index (`index.json`), and search log (`SEARCH_LOG.md`).
- `knowledge/` — Curated mathematical definitions, theorems, equivalences, techniques, and open problems.
- `python/` — Reproducible Python environment (`uv` + `pyproject.toml`), exact arithmetic library, corpus search engine, and tests.
- `rust/` — High-performance Rust arbitrary-precision arithmetic, factorized integer representation, JSON CLI, tests, and benchmarks.
- `lean/` — Lean 4 + Mathlib project with modular number theory scaffolding and the exact formal statement of `CarmichaelConjecture`.
- `sage/` & `pari/` — CAS examples and invocation documentation.
- `research/` — Strategies, hypotheses, lemmas, proofs, failed attempts, and discoveries.
- `paper/` — Compilable `amsart` LaTeX manuscript template.
- `scripts/` — Automation, tool bridges, and verification runners.

## Quick Verification

Run the PowerShell task runner (or `Makefile` targets):

```powershell
.\scripts\lab.ps1 doctor
.\scripts\lab.ps1 verify-all
```

See `TOOLS.md` and `ENVIRONMENT_REPORT.md` for full usage details.
