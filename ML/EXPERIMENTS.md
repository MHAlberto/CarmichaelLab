# EXPERIMENTS.md — PomeranceML Experiment Registry

## `ML-EXP-001` — Baseline Multi-Dataset Generation, EDA, Models 01–07, and Directed Probes
- **Date:** 2026-12-13
- **Engine:** `ML/rust/target/release/pomeranceml-gen.exe` (Rust 1.100.1 + Rayon + `carmichaellab-rs` deterministic Miller–Rabin)
- **Datasets:**
  - Dataset A: $1 \le n \le 10^6$ (1,000,000 complete rows, 2.83s, 45.3 MB Parquet)
  - Dataset B: $n = a^2$ for all squarefree $1 \le a \le 10^6$ (607,926 complete rows, 12.76s, 47.3 MB Parquet)
  - Dataset C: 10,000 specialized prime supports (3,507 complete, 6,493 flagged incomplete, 25.28s, 2.65 MB Parquet)
- **Validation:** `python/validation/validate_and_parquet.py` — 360/360 exact matches vs. SymPy (0 mismatches).
- **Pipelines Executed:**
  - `python/analysis/eda_pipeline.py` → `reports/eda_summary.json` + `figures/fig01..fig04.png`
  - `python/training/train_models.py` (51.79s) → `reports/models_summary.json` + `figures/fig05_catboost_shap_importance.png` + `models/catboost_logF.cbm`
  - `python/analysis/hypothesis_prober.py` → `reports/hypothesis_probes.json`
  - `python/analysis/build_and_run_notebooks.py` → 12 executed Jupyter notebooks (`notebooks/01..12`)

## `ML-EXP-002` — 5× Dataset Expansion ($8.04\text{M}$ rows), 12 Models + Lower-Envelope LP, and 12 Mini-Properties
- **Date:** 2026-12-13
- **Plan:** `PLAN_ITERACION_002.md`
- **Engine:** `ML/rust/target/release/pomeranceml-gen.exe` (resumed from checkpoints + new adversarial `safe_prime_adv` and `low_mod12_adv` families in Dataset C)
- **Datasets (8,046,904 complete exact evaluations, 2m 26s total):**
  - Dataset A: $1 \le n \le 5 \times 10^6$ (5,000,000 complete rows, 0 incomplete, 13.08s resumed, 244.8 MB Parquet)
  - Dataset B: $n = a^2$ for all squarefree $1 \le a \le 5 \times 10^6$ ($n \le 2.5 \times 10^{13}$, 3,039,633 complete rows, 0 incomplete, 98.23s resumed, 244.5 MB Parquet)
  - Dataset C v2: 25,000 specialized + adversarial supports (7,271 complete, 17,729 flagged incomplete, 33.94s, 6.19 MB Parquet)
- **Validation:** `python/validation/validate_and_parquet.py` — **600/600 exact matches** vs. SymPy (0 mismatches).
- **Pipelines:**
  - `python/analysis/mini_properties_v2.py` (5.47s) → `reports/mini_properties_v2.json` (12 mini-properties `ML-PROP-01`..`12`)
  - `python/training/train_models_v2.py` → `reports/models_v2_summary.json` + `figures/fig06_model_comparison_v2.png` + `figures/fig07_lower_envelope_v2.png`
  - `python/analysis/build_notebook_13.py` → `notebooks/13_iteration_002_expanded.ipynb`

## `ML-EXP-003` — Arithmetic Structures, Constructive Chains, Prachar $\omega^*$, Bernoulli Denominators & Adversarial Refutation
- **Date:** 2026-12-13
- **Report:** `EXPERIMENT_003.md`
- **Engines:**
  - `ML/rust/src/bin/exp003.rs` (19.85s) → `reports/exp003_abc_rust.json` (`EXP-003-A`, `EXP-003-B`, `EXP-003-C`)
  - `ML/python/analysis/exp003_def.py` (16.51s) → `reports/exp003_def_python.json` (`EXP-003-D`, `EXP-003-E`, `EXP-003-F`)
- **Key Outcomes:** Refuted odd-prime non-decreasing monotonicity (`ML-FAIL-004`, 29 exact Cunningham-chain counterexamples, SymPy-verified); proved `ML-LEM-005`..`009`; verified $0$ unitary $F(a^2)=1$ values across `76,245` safe-prime triples up to $n \approx 6\times 10^{18}$; audited `M12` rounding; indexed 7 additional mandatory papers (25 total / 16 OA PDFs).
