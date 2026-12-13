# PomeranceML — Experimental & Machine Learning Module (`ML/`)

**PomeranceML** investigates the Pomerance obstruction set
$$W(n) = \{p \in \mathbb{P} : (p - 1) \mid \varphi(n),\ p^2 \nmid n\}$$
and its arithmetic functions $F(n) = \lvert W(n)\rvert$, $G(n) = \min W(n)$, $H(n) = \max W(n)$, and $E(n) = \lvert\{p \in W(n) : p \nmid n\}\rvert$ using an exact Rust data engine (`ML/rust/`) and interpretable Machine Learning (`ML/python/`, `ML/notebooks/`).

## Key Artifacts

- [BITACORA.md](BITACORA.md) — Chronological experiment & discovery log.
- [STATE.md](STATE.md) — Live experimental state and next priorities.
- [RESULTS.md](RESULTS.md) — Exact dataset statistics, model benchmarks, and empirical discoveries (`ML-RES-*`).
- [HYPOTHESES.md](HYPOTHESES.md) — Proven candidate lemmas (`ML-LEM-*`), open hypotheses (`ML-HYP-*`), and refutations (`ML-FAIL-*`).
- [PLAN_ITERACION_002.md](PLAN_ITERACION_002.md) — Expanded Iteration 002 plan (`ML-EXP-002`: 8.04M rows, 12 models, 12 mini-properties).
- [EXPERIMENTS.md](EXPERIMENTS.md) — Reproducible experiment catalog (`ML-EXP-001`, `ML-EXP-002`).
- [paper/main.tex](paper/main.tex) · [paper/main.pdf](paper/main.pdf) — English `amsart` manuscript.
- [notebooks/](notebooks/) — 13 executed Jupyter notebooks (`01_dataset_validation.ipynb` to `13_iteration_002_expanded.ipynb`).
- [figures/](figures/) — Saved EDA and SHAP plots.
- [data/samples/](data/samples/) & [data/metadata/](data/metadata/) — 500-row CSV samples and exact JSON summaries (full Parquet files excluded from Git via `.gitignore`).
