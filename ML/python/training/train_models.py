"""ML-EXP-001 Model Suite (Models 01-07) with strict anti-leakage and magnitude-interval splits."""
from __future__ import annotations

import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
from catboost import CatBoostRegressor
from sklearn.ensemble import IsolationForest, RandomForestRegressor
from sklearn.linear_model import LinearRegression, QuantileRegressor, Ridge
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeRegressor, export_text


ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")
PROC_DIR = ML_ROOT / "data" / "processed"
FIG_DIR = ML_ROOT / "figures"
REP_DIR = ML_ROOT / "reports"
MOD_DIR = ML_ROOT / "models"
FIG_DIR.mkdir(parents=True, exist_ok=True)
REP_DIR.mkdir(parents=True, exist_ok=True)
MOD_DIR.mkdir(parents=True, exist_ok=True)

# Strictly non-leaking input features (NO candidate_prime_count, failure_density, external/internal counts, etc.)
SAFE_FEATURES = [
    "log_n",
    "omega",
    "big_omega",
    "log_tau",
    "log_phi_tau",
    "phi_omega",
    "smallest_prime",
    "log_largest_prime",
    "min_exponent",
    "max_exponent",
    "v2",
    "v3",
    "v5",
    "v7",
    "totient_ratio",
    "is_squarefree",
    "is_powerful",
    "prime_prefix_length",
    "first_missing_prime",
]


def prepare_df(name: str) -> pd.DataFrame:
    df = pd.read_parquet(PROC_DIR / f"dataset_{name}.parquet")
    num_cols = [
        "log_n", "omega", "big_omega", "tau", "phi_tau", "phi_omega",
        "smallest_prime", "largest_prime", "min_exponent", "max_exponent",
        "v2", "v3", "v5", "v7", "totient_ratio", "is_squarefree", "is_powerful",
        "prime_prefix_length", "first_missing_prime", "failure_count",
        "first_failure_prime", "last_failure_prime", "external_failure_count",
        "internal_failure_count", "candidate_prime_count", "failure_density",
        "satisfies_pomerance", "computation_complete",
    ]
    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[df["computation_complete"] == 1].copy()
    df["log_tau"] = np.log1p(df["tau"].clip(lower=0))
    df["log_phi_tau"] = np.log1p(df["phi_tau"].clip(lower=0))
    df["log_largest_prime"] = np.log1p(df["largest_prime"].clip(lower=0))
    df["log_F"] = np.log1p(df["failure_count"].clip(lower=0))
    return df


def eval_preds(y_true_raw: np.ndarray, y_pred_raw: np.ndarray) -> dict:
    y_pred_clip = np.clip(y_pred_raw, 0.0, None)
    low_mask = y_true_raw <= 15
    return {
        "mae": round(float(mean_absolute_error(y_true_raw, y_pred_clip)), 4),
        "rmse": round(float(root_mean_squared_error(y_true_raw, y_pred_clip)), 4),
        "r2": round(float(r2_score(y_true_raw, y_pred_clip)), 4),
        "r2_log": round(float(r2_score(np.log1p(y_true_raw), np.log1p(y_pred_clip))), 4),
        "low_tail_mae_F_le_15": round(float(mean_absolute_error(y_true_raw[low_mask], y_pred_clip[low_mask])), 4)
        if low_mask.any()
        else None,
    }


def symbolic_discovery(df_train: pd.DataFrame, df_test: pd.DataFrame, df_c: pd.DataFrame) -> dict:
    """
    Model 07 — Symbolic Regression & Exact Lower-Bound Formula Discovery.
    Evaluates a curated, mathematically interpretable library of candidate closed-form
    expressions for log(F(n)) and F(n) (power laws, logarithmic corrections, omega/ratio terms)
    and tests universal lower-bound inequalities F(n) >= f(n) across all datasets.
    """
    def build_basis(df: pd.DataFrame) -> dict[str, np.ndarray]:
        phi_tau = df["phi_tau"].to_numpy(dtype=float).clip(min=1.0)
        log_n = df["log_n"].to_numpy(dtype=float).clip(min=1.0)
        omega = df["omega"].to_numpy(dtype=float)
        phi_omega = df["phi_omega"].to_numpy(dtype=float)
        ratio = df["totient_ratio"].to_numpy(dtype=float)
        pref = df["prime_prefix_length"].to_numpy(dtype=float)
        return {
            "log(tau(phi))": np.log(phi_tau),
            "log(log(n)+1)": np.log(log_n + 1.0),
            "omega": omega,
            "phi_omega": phi_omega,
            "totient_ratio": ratio,
            "prime_prefix_length": pref,
            "sqrt(log(tau(phi)))": np.sqrt(np.log(phi_tau)),
            "log(tau(phi))/log(log(n)+2)": np.log(phi_tau) / np.log(log_n + 2.0),
        }

    tr_b = build_basis(df_train)
    te_b = build_basis(df_test)
    c_b = build_basis(df_c)

    y_tr_log = np.log(df_train["failure_count"].to_numpy(dtype=float).clip(min=1.0))
    y_te_raw = df_test["failure_count"].to_numpy(dtype=float)
    y_c_raw = df_c["failure_count"].to_numpy(dtype=float)

    # Candidate symbolic templates (complexity 1 to 3 terms)
    templates = [
        ("c * tau(phi)^a", ["log(tau(phi))"]),
        ("c * tau(phi)^a / (log(n)+1)^b", ["log(tau(phi))", "log(log(n)+1)"]),
        ("c * tau(phi)^a * exp(b * omega)", ["log(tau(phi))", "omega"]),
        ("c * tau(phi)^a * exp(b * prime_prefix_length)", ["log(tau(phi))", "prime_prefix_length"]),
        ("c * tau(phi)^a / (log(n)+1)^b * exp(d * omega)", ["log(tau(phi))", "log(log(n)+1)", "omega"]),
        ("c * tau(phi)^a / (log(n)+1)^b * exp(d * totient_ratio)", ["log(tau(phi))", "log(log(n)+1)", "totient_ratio"]),
        ("c * tau(phi)^a / (log(n)+1)^b * exp(d * phi_omega)", ["log(tau(phi))", "log(log(n)+1)", "phi_omega"]),
    ]

    discovered = []
    for desc, cols in templates:
        X_tr = np.column_stack([tr_b[k] for k in cols])
        X_te = np.column_stack([te_b[k] for k in cols])
        X_c = np.column_stack([c_b[k] for k in cols])

        reg = LinearRegression().fit(X_tr, y_tr_log)
        pred_te = np.exp(reg.predict(X_te))
        pred_c = np.exp(reg.predict(X_c))
        coeffs = {k: round(float(v), 5) for k, v in zip(cols, reg.coef_)}
        c_const = round(float(np.exp(reg.intercept_)), 5)

        # Build human-readable symbolic equation
        if desc == "c * tau(phi)^a":
            eq = f"F(n) ~ {c_const} * tau(phi(n))^{coeffs['log(tau(phi))']}"
        elif desc == "c * tau(phi)^a / (log(n)+1)^b":
            eq = f"F(n) ~ {c_const} * tau(phi(n))^{coeffs['log(tau(phi))']} * (log(n)+1)^{coeffs['log(log(n)+1)']}"
        else:
            terms = " + ".join(f"{v:+.4f}*{k}" for k, v in coeffs.items())
            eq = f"log F(n) ~ {reg.intercept_:.4f} {terms}"

        discovered.append({
            "template": desc,
            "formula": eq,
            "complexity": len(cols) + 1,
            "intercept": round(float(reg.intercept_), 5),
            "coeffs": coeffs,
            "test_B_large": eval_preds(y_te_raw, pred_te),
            "test_C_ood": eval_preds(y_c_raw, pred_c),
        })

    # Test empirical lower-bound ratios F(n) / f(n) across ALL complete Dataset B + C rows
    all_df = pd.concat([df_train, df_test, df_c], ignore_index=True)
    F_all = all_df["failure_count"].to_numpy(dtype=float)
    pt_all = all_df["phi_tau"].to_numpy(dtype=float).clip(min=1.0)
    ln_all = all_df["log_n"].to_numpy(dtype=float).clip(min=1.0)
    om_all = all_df["omega"].to_numpy(dtype=float)

    lower_bounds = []
    for name, denom in [
        ("tau(phi(n))^0.5 / log(n)", (pt_all ** 0.5) / ln_all),
        ("tau(phi(n))^0.75 / log(n)", (pt_all ** 0.75) / ln_all),
        ("tau(phi(n)) / (log(n)^2)", pt_all / (ln_all ** 2)),
        ("log2(tau(phi(n)))", np.log2(pt_all).clip(min=1.0)),
        ("tau(phi(n)) / log(phi(n)+2)", pt_all / (ln_all + 2.0)),
    ]:
        ratios = F_all / denom
        idx_min = int(np.argmin(ratios))
        row_min = all_df.iloc[idx_min]
        lower_bounds.append({
            "candidate_denom": name,
            "min_ratio_F_over_denom": round(float(ratios[idx_min]), 6),
            "p01_ratio": round(float(np.quantile(ratios, 0.01)), 6),
            "median_ratio": round(float(np.median(ratios)), 6),
            "worst_case_n": str(row_min["n"]),
            "worst_case_a": str(row_min["a"]),
            "worst_case_F": int(row_min["failure_count"]),
            "worst_case_phi_tau": int(row_min["phi_tau"]),
        })

    return {"symbolic_models": discovered, "lower_bound_probes": lower_bounds}


def main() -> None:
    t0 = time.perf_counter()
    df_b = prepare_df("b")
    df_c = prepare_df("c")

    # Magnitude-interval split on Dataset B (by root a = sqrt(n)):
    # Train: a <= 500,000 | Val: 500,000 < a <= 750,000 | Test (larger magnitude): 750,000 < a <= 1,000,000
    a_vals = df_b["a"].astype(np.int64)
    train_df = df_b[a_vals <= 500_000].copy()
    val_df = df_b[(a_vals > 500_000) & (a_vals <= 750_000)].copy()
    test_df = df_b[a_vals > 750_000].copy()

    # Subsample train for RF/Quantile speed while keeping full evaluation on val, test, and Dataset C
    train_sub = train_df.sample(n=min(120_000, len(train_df)), random_state=42)
    X_tr, y_tr_log, y_tr = train_sub[SAFE_FEATURES], train_sub["log_F"].to_numpy(), train_sub["failure_count"].to_numpy()
    X_va, y_va = val_df[SAFE_FEATURES], val_df["failure_count"].to_numpy()
    X_te, y_te = test_df[SAFE_FEATURES], test_df["failure_count"].to_numpy()
    X_c, y_c = df_c[SAFE_FEATURES], df_c["failure_count"].to_numpy()

    results: dict = {
        "split_info": {
            "train_rows_full": int(len(train_df)),
            "train_rows_used": int(len(train_sub)),
            "val_rows": int(len(val_df)),
            "test_large_rows": int(len(test_df)),
            "test_C_ood_rows": int(len(df_c)),
            "features": SAFE_FEATURES,
        },
        "models": {},
    }

    # --- Model 01: Linear Regression (in log1p space -> expm1) ---
    m01 = make_pipeline(StandardScaler(), LinearRegression())
    m01.fit(X_tr, y_tr_log)
    results["models"]["01_linear_regression"] = {
        "val": eval_preds(y_va, np.expm1(m01.predict(X_va))),
        "test_large": eval_preds(y_te, np.expm1(m01.predict(X_te))),
        "test_C_ood": eval_preds(y_c, np.expm1(m01.predict(X_c))),
    }

    # --- Model 02: Polynomial Regression (degree 2 + Ridge) ---
    m02 = make_pipeline(StandardScaler(), PolynomialFeatures(degree=2, include_bias=False), Ridge(alpha=10.0))
    m02.fit(X_tr, y_tr_log)
    results["models"]["02_polynomial_deg2"] = {
        "val": eval_preds(y_va, np.expm1(m02.predict(X_va))),
        "test_large": eval_preds(y_te, np.expm1(m02.predict(X_te))),
        "test_C_ood": eval_preds(y_c, np.expm1(m02.predict(X_c))),
    }

    # --- Model 03: Interpretable Decision Tree (max_depth=4) ---
    m03 = DecisionTreeRegressor(max_depth=4, min_samples_leaf=200, random_state=42)
    m03.fit(X_tr, y_tr_log)
    tree_rules = export_text(m03, feature_names=SAFE_FEATURES)
    results["models"]["03_decision_tree_d4"] = {
        "val": eval_preds(y_va, np.expm1(m03.predict(X_va))),
        "test_large": eval_preds(y_te, np.expm1(m03.predict(X_te))),
        "test_C_ood": eval_preds(y_c, np.expm1(m03.predict(X_c))),
        "rules_text": tree_rules,
    }

    # --- Model 04: Random Forest ---
    m04 = RandomForestRegressor(n_estimators=80, max_depth=14, min_samples_leaf=10, n_jobs=-1, random_state=42)
    m04.fit(X_tr, y_tr_log)
    rf_imp = {f: round(float(v), 4) for f, v in sorted(zip(SAFE_FEATURES, m04.feature_importances_), key=lambda x: -x[1])}
    results["models"]["04_random_forest"] = {
        "val": eval_preds(y_va, np.expm1(m04.predict(X_va))),
        "test_large": eval_preds(y_te, np.expm1(m04.predict(X_te))),
        "test_C_ood": eval_preds(y_c, np.expm1(m04.predict(X_c))),
        "feature_importances": rf_imp,
    }

    # --- Model 05: CatBoost + SHAP ---
    m05 = CatBoostRegressor(iterations=600, depth=6, learning_rate=0.06, random_seed=42, verbose=False, thread_count=-1)
    m05.fit(X_tr, y_tr_log, eval_set=(X_va, np.log1p(y_va)), verbose=False)
    m05.save_model(str(MOD_DIR / "catboost_logF.cbm"))
    cb_pred_te = np.expm1(m05.predict(X_te))
    cb_pred_c = np.expm1(m05.predict(X_c))

    shap_sample = X_te.sample(n=min(3000, len(X_te)), random_state=42)
    explainer = shap.TreeExplainer(m05)
    shap_vals = explainer.shap_values(shap_sample)
    mean_abs_shap = {
        f: round(float(v), 5)
        for f, v in sorted(zip(SAFE_FEATURES, np.abs(shap_vals).mean(axis=0)), key=lambda x: -x[1])
    }

    # SHAP bar plot
    fig, ax = plt.subplots(figsize=(8, 5.2))
    top_f = list(mean_abs_shap.keys())[:10][::-1]
    top_v = [mean_abs_shap[k] for k in top_f]
    ax.barh(top_f, top_v, color="#1f77b4")
    ax.set_xlabel("Mean |SHAP value| on log(1 + F(n))")
    ax.set_title("CatBoost SHAP Feature Importance (Dataset B — Test Large Magnitude)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig05_catboost_shap_importance.png", dpi=150)
    plt.close(fig)

    results["models"]["05_catboost_shap"] = {
        "val": eval_preds(y_va, np.expm1(m05.predict(X_va))),
        "test_large": eval_preds(y_te, cb_pred_te),
        "test_C_ood": eval_preds(y_c, cb_pred_c),
        "mean_abs_shap": mean_abs_shap,
    }

    # --- Model 06: Isolation Forest + Quantile Regression (tau = 0.05) on lower tail ---
    q_sub = train_sub.sample(n=25_000, random_state=42)
    q_scaler = StandardScaler()
    Xq_tr = q_scaler.fit_transform(q_sub[SAFE_FEATURES])
    q05 = QuantileRegressor(quantile=0.05, alpha=0.001, solver="highs")
    q05.fit(Xq_tr, q_sub["log_F"].to_numpy())
    q05_pred_te = np.expm1(q05.predict(q_scaler.transform(X_te)))
    below_q05_rate = float((y_te < q05_pred_te).mean())

    # Residuals: unusually low F(n) relative to CatBoost expectation
    test_anom = test_df.copy()
    test_anom["pred_F"] = cb_pred_te
    test_anom["log_residual"] = np.log1p(test_anom["failure_count"]) - np.log1p(cb_pred_te.clip(min=0.0))
    iso = IsolationForest(n_estimators=100, contamination=0.01, random_state=42, n_jobs=-1)
    iso_feats = test_anom[["log_phi_tau", "log_F", "omega", "prime_prefix_length", "log_residual"]].to_numpy()
    test_anom["iso_score"] = iso.fit_predict(iso_feats)
    extreme_low = test_anom[test_anom["iso_score"] == -1].nsmallest(15, "log_residual")[
        ["n", "a", "omega", "phi_tau", "failure_count", "pred_F", "log_residual", "first_failure_prime", "prime_prefix_length"]
    ].to_dict(orient="records")

    results["models"]["06_quantile_and_isolation_forest"] = {
        "q05_empirical_below_rate_test": round(below_q05_rate, 4),
        "q05_min_pred_test": round(float(q05_pred_te.min()), 4),
        "extreme_low_F_anomalies": extreme_low,
    }

    # --- Model 07: Symbolic Regression & Lower-Bound Formula Discovery ---
    results["models"]["07_symbolic_regression"] = symbolic_discovery(train_sub, test_df, df_c)
    results["elapsed_seconds"] = round(time.perf_counter() - t0, 2)

    out = REP_DIR / "models_summary.json"
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"All 7 models trained and evaluated in {results['elapsed_seconds']}s -> {out}")
    for mname, mdata in results["models"].items():
        if "test_large" in mdata:
            print(f"  {mname:26s} | test_large R2_log={mdata['test_large']['r2_log']:.4f}, MAE={mdata['test_large']['mae']:.2f} | OOD(C) R2_log={mdata['test_C_ood']['r2_log']:.4f}")


if __name__ == "__main__":
    main()
