"""ML-EXP-001 Exploratory Data Analysis over Datasets A, B, and C."""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats


ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")
PROC_DIR = ML_ROOT / "data" / "processed"
FIG_DIR = ML_ROOT / "figures"
REP_DIR = ML_ROOT / "reports"
FIG_DIR.mkdir(parents=True, exist_ok=True)
REP_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook")


def load_dataset(name: str) -> pd.DataFrame:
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
    df["log_phi_tau"] = np.log1p(df["phi_tau"].clip(lower=0))
    df["log_failure_count"] = np.log1p(df["failure_count"].clip(lower=0))
    return df


def summarize_dataset(df: pd.DataFrame, label: str) -> dict:
    comp = df[df["computation_complete"] == 1].copy()
    feat_cols = [
        "log_n", "omega", "big_omega", "tau", "phi_tau", "log_phi_tau", "phi_omega",
        "smallest_prime", "largest_prime", "v2", "v3", "v5", "v7",
        "totient_ratio", "is_squarefree", "is_powerful",
        "prime_prefix_length", "first_missing_prime",
    ]
    pearson = {}
    spearman = {}
    for c in feat_cols:
        if comp[c].nunique() > 1:
            pearson[c] = round(float(comp[c].corr(comp["failure_count"], method="pearson")), 4)
            spearman[c] = round(float(comp[c].corr(comp["failure_count"], method="spearman")), 4)

    # Low-obstruction cases (smallest F(n))
    low = comp.nsmallest(15, ["failure_count", "log_n"])[
        ["n", "a", "family", "omega", "phi_tau", "failure_count", "first_failure_prime", "external_failure_count", "internal_failure_count"]
    ].to_dict(orient="records")

    # Distribution by omega
    by_omega = (
        comp.groupby("omega")["failure_count"]
        .agg(["count", "min", "median", "mean", "max"])
        .reset_index()
        .to_dict(orient="records")
    )

    # Magnitude intervals (decades in log10(n))
    comp["log10_bin"] = np.floor(comp["log_n"] / np.log(10.0)).astype(int)
    by_mag = (
        comp.groupby("log10_bin")["failure_count"]
        .agg(["count", "min", "median", "mean", "max"])
        .reset_index()
        .to_dict(orient="records")
    )

    # Distribution of G(n) = first_failure_prime (top 10 most common smallest witnesses)
    g_top = comp["first_failure_prime"].value_counts().head(10).to_dict()
    g_top = {str(int(k)): int(v) for k, v in g_top.items()}

    # External vs internal witnesses
    ext_zero = int((comp["external_failure_count"] == 0).sum())
    ext_zero_examples = comp[comp["external_failure_count"] == 0].head(10)[
        ["n", "a", "failure_count", "internal_failure_count", "first_failure_prime"]
    ].to_dict(orient="records")

    return {
        "label": label,
        "total_rows": int(len(df)),
        "complete_rows": int(len(comp)),
        "incomplete_rows": int(len(df) - len(comp)),
        "pomerance_satisfies_count": int(comp["satisfies_pomerance"].sum()),
        "F_stats": {
            "min": int(comp["failure_count"].min()),
            "p05": float(comp["failure_count"].quantile(0.05)),
            "p25": float(comp["failure_count"].quantile(0.25)),
            "median": float(comp["failure_count"].median()),
            "mean": float(comp["failure_count"].mean()),
            "p95": float(comp["failure_count"].quantile(0.95)),
            "max": int(comp["failure_count"].max()),
        },
        "G_stats": {
            "min": int(comp["first_failure_prime"].min()),
            "median": float(comp["first_failure_prime"].median()),
            "p95": float(comp["first_failure_prime"].quantile(0.95)),
            "max": int(comp["first_failure_prime"].max()),
            "top_values": g_top,
        },
        "E_stats": {
            "min": int(comp["external_failure_count"].min()),
            "median": float(comp["external_failure_count"].median()),
            "mean": float(comp["external_failure_count"].mean()),
            "max": int(comp["external_failure_count"].max()),
            "zero_external_count": ext_zero,
            "zero_external_examples": ext_zero_examples,
        },
        "pearson_with_F": pearson,
        "spearman_with_F": spearman,
        "by_omega": by_omega,
        "by_log10_magnitude": by_mag,
        "lowest_F_examples": low,
    }


def make_figures(df_a: pd.DataFrame, df_b: pd.DataFrame, df_c: pd.DataFrame) -> None:
    a = df_a[df_a["computation_complete"] == 1]
    b = df_b[df_b["computation_complete"] == 1]
    c = df_c[df_c["computation_complete"] == 1]

    # Figure 1: Distribution of log10(F(n)) across Datasets A, B, C
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    for ax, df, title, col in [
        (axes[0], a, "Dataset A: 1 <= n <= 10^6", "#1f77b4"),
        (axes[1], b, "Dataset B: n = a^2 (sqfree a <= 10^6)", "#2ca02c"),
        (axes[2], c, "Dataset C: Specialized Supports", "#d62728"),
    ]:
        vals = np.log10(df["failure_count"].clip(lower=1))
        ax.hist(vals, bins=40, color=col, alpha=0.8, edgecolor="white")
        ax.set_title(title)
        ax.set_xlabel("log10(F(n))")
        ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig01_F_distributions_ABC.png", dpi=150)
    plt.close(fig)

    # Figure 2: F(n) vs tau(phi(n)) on log-log scale (sample of Dataset B)
    sample_b = b.sample(n=min(25_000, len(b)), random_state=42)
    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    sc = ax.scatter(
        np.log10(sample_b["phi_tau"].clip(lower=1)),
        np.log10(sample_b["failure_count"].clip(lower=1)),
        c=sample_b["omega"],
        cmap="viridis",
        s=6,
        alpha=0.45,
    )
    plt.colorbar(sc, ax=ax, label="omega(n)")
    ax.set_xlabel("log10(tau(phi(n)))")
    ax.set_ylabel("log10(F(n))")
    ax.set_title("Dataset B: Scaling of F(n) vs tau(phi(n)) colored by omega(n)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig02_F_vs_phi_tau_datasetB.png", dpi=150)
    plt.close(fig)

    # Figure 3: Correlation heatmap on Dataset B
    corr_cols = [
        "log_n", "omega", "log_phi_tau", "phi_omega", "v2", "v3",
        "totient_ratio", "prime_prefix_length", "first_missing_prime",
        "log_failure_count", "first_failure_prime",
    ]
    corr = b[corr_cols].corr(method="spearman")
    fig, ax = plt.subplots(figsize=(9, 7.5))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax, square=True)
    ax.set_title("Spearman Correlation Matrix — Dataset B (n = a^2, squarefree a <= 10^6)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig03_spearman_heatmap_datasetB.png", dpi=150)
    plt.close(fig)

    # Figure 4: Distribution of F(n) by omega(n) in Dataset B
    fig, ax = plt.subplots(figsize=(8, 4.8))
    b_sub = b[b["omega"].between(1, 7)].copy()
    b_sub["log10_F"] = np.log10(b_sub["failure_count"].clip(lower=1))
    sns.boxplot(data=b_sub, x="omega", y="log10_F", ax=ax, color="#4c72b0")
    ax.set_xlabel("omega(n) (distinct prime factors)")
    ax.set_ylabel("log10(F(n))")
    ax.set_title("Dataset B: Obstruction Count F(n) Conditioned on omega(n)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig04_F_by_omega_datasetB.png", dpi=150)
    plt.close(fig)


def main() -> None:
    df_a = load_dataset("a")
    df_b = load_dataset("b")
    df_c = load_dataset("c")

    summary = {
        "A": summarize_dataset(df_a, "Dataset A (1 <= n <= 10^6)"),
        "B": summarize_dataset(df_b, "Dataset B (n = a^2, squarefree a <= 10^6)"),
        "C": summarize_dataset(df_c, "Dataset C (Specialized prime supports)"),
    }
    # Add Dataset C breakdown by family
    c_comp = df_c[df_c["computation_complete"] == 1]
    summary["C"]["by_family"] = (
        c_comp.groupby("family")["failure_count"]
        .agg(["count", "min", "median", "mean", "max"])
        .reset_index()
        .to_dict(orient="records")
    )

    make_figures(df_a, df_b, df_c)
    out = REP_DIR / "eda_summary.json"
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"EDA complete. Saved {out} and 4 figures in {FIG_DIR}.")
    for k in ("A", "B", "C"):
        s = summary[k]
        print(f"Dataset {k}: complete={s['complete_rows']}/{s['total_rows']}, F min={s['F_stats']['min']}, med={s['F_stats']['median']:.1f}, max={s['F_stats']['max']}, Pomerance hits={s['pomerance_satisfies_count']}")


if __name__ == "__main__":
    main()
