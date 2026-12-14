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
- [EXPERIMENT_003.md](EXPERIMENT_003.md) — Iteration 003 technical report (`EXP-003-A..F`, Cunningham-chain refutation `ML-FAIL-004`).
- [LITERATURE_REVIEW.md](LITERATURE_REVIEW.md) & [REDISCOVERIES.md](REDISCOVERIES.md) — Mandatory literature synthesis and strict originality audit.
- [CONSTRUCTIVE_CHAINS.md](CONSTRUCTIVE_CHAINS.md) & [BERNOULLI_CONNECTION.md](BERNOULLI_CONNECTION.md) — Operator $T$, Kleene chain $S_k$, M. H. Alberto's $R_k/C_k$, and Bernoulli denominators $D_{\varphi(a^2)}$.
- [NEW_LEMMAS.md](NEW_LEMMAS.md) & [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) — Rigorously proved lemmas (`ML-LEM-001..009`) for Lean 4 handoff and prioritized open problems.
- [EXPERIMENTS.md](EXPERIMENTS.md) — Reproducible experiment catalog (`ML-EXP-001`, `ML-EXP-002`, `ML-EXP-003`).
- [paper/main.tex](paper/main.tex) · [paper/main.pdf](paper/main.pdf) — English `amsart` manuscript.
- [notebooks/](notebooks/) — 13 executed Jupyter notebooks (`01_dataset_validation.ipynb` to `13_iteration_002_expanded.ipynb`).
- [figures/](figures/) — Saved EDA and SHAP plots.
- [data/samples/](data/samples/) & [data/metadata/](data/metadata/) — 500-row CSV samples and exact JSON summaries (full Parquet files excluded from Git via `.gitignore`).
