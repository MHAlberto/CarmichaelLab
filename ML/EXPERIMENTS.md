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
