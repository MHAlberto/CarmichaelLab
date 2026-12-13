"""ML-EXP-001 Directed Hypothesis Testing & Counterexample Probing across Datasets A, B, C."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
import sympy


ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")
PROC_DIR = ML_ROOT / "data" / "processed"
REP_DIR = ML_ROOT / "reports"


def load_clean(name: str) -> pd.DataFrame:
    df = pd.read_parquet(PROC_DIR / f"dataset_{name}.parquet")
    for c in [
        "log_n", "omega", "big_omega", "tau", "phi_tau", "phi_omega",
        "smallest_prime", "largest_prime", "v2", "v3", "v5", "v7",
        "totient_ratio", "is_squarefree", "is_powerful",
        "prime_prefix_length", "first_missing_prime", "failure_count",
        "first_failure_prime", "last_failure_prime", "external_failure_count",
        "internal_failure_count", "candidate_prime_count", "failure_density",
        "satisfies_pomerance", "computation_complete",
    ]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df[df["computation_complete"] == 1].copy()


def main() -> None:
    df_a = load_clean("a")
    df_b = load_clean("b")
    df_c = load_clean("c")

    probes: dict = {}

    # 1. Exact distribution of minimal F(n) = 1, 2, 3 in Dataset A and Dataset B
    for tag, df in (("A", df_a), ("B", df_b), ("C", df_c)):
        vc = df["failure_count"].value_counts().sort_index()
        small_counts = {str(int(k)): int(vc.get(k, 0)) for k in range(0, 8)}
        f_eq_1 = df[df["failure_count"] == 1][["n", "a", "family", "omega", "phi_tau", "first_failure_prime"]].head(20).to_dict(orient="records")
        f_eq_2 = df[df["failure_count"] == 2][["n", "a", "family", "omega", "phi_tau", "first_failure_prime", "last_failure_prime"]].head(15).to_dict(orient="records")
        probes[f"small_F_dataset_{tag}"] = {
            "counts_F_0_to_7": small_counts,
            "examples_F_eq_1": f_eq_1,
            "examples_F_eq_2": f_eq_2,
        }

    # 2. Check ML-HYP-001: For squarefree a >= 3, is F(a^2) >= 2 always? And for a >= 7, is F(a^2) >= 3?
    b_a = df_b["a"].astype(np.int64)
    b_ge3 = df_b[b_a >= 3]
    b_f_le_2 = df_b[df_b["failure_count"] <= 2][["a", "n", "omega", "phi_tau", "failure_count", "first_failure_prime", "last_failure_prime"]].to_dict(orient="records")
    b_f_le_3 = df_b[df_b["failure_count"] <= 3]
    probes["dataset_B_minimal_F"] = {
        "max_a_with_F_eq_1": int(b_a[df_b["failure_count"] == 1].max()) if (df_b["failure_count"] == 1).any() else None,
        "count_F_le_2": len(b_f_le_2),
        "all_F_le_2": b_f_le_2,
        "count_F_eq_3": int((df_b["failure_count"] == 3).sum()),
        "max_a_with_F_le_3": int(b_a[df_b["failure_count"] <= 3].max()) if len(b_f_le_3) else None,
        "min_F_for_a_ge_100": int(df_b[b_a >= 100]["failure_count"].min()),
        "min_F_for_a_ge_10000": int(df_b[b_a >= 10_000]["failure_count"].min()),
        "min_F_for_a_ge_100000": int(df_b[b_a >= 100_000]["failure_count"].min()),
    }

    # 3. Check ML-HYP-002 (Refutation test!): Is F(a^2) >= omega(a) always true in Dataset B?
    viol_omega = df_b[df_b["failure_count"] < df_b["omega"]]
    probes["test_F_ge_omega_in_B"] = {
        "violations_count": int(len(viol_omega)),
        "examples": viol_omega.head(10)[["a", "n", "omega", "failure_count", "first_failure_prime"]].to_dict(orient="records"),
    }

    # 4. Check ML-HYP-003: External failure count E(n) == 0 in Dataset A
    a_ext0 = df_a[df_a["external_failure_count"] == 0]
    probes["dataset_A_zero_external"] = {
        "count": int(len(a_ext0)),
        "all_or_first_20": a_ext0.head(20)[["n", "omega", "failure_count", "internal_failure_count", "first_failure_prime"]].to_dict(orient="records"),
    }

    # 5. Prime addition sensitivity in Dataset B: compare F((a*p)^2) - F(a^2) for a <= 2000, p in {2, 3, 5, 7, 11}
    b_map = dict(zip(b_a.to_numpy(), df_b["failure_count"].to_numpy()))
    add_stats = {}
    for p in (2, 3, 5, 7, 11):
        diffs = []
        decreases = []
        for a_val, f_val in list(b_map.items()):
            if a_val > 50_000 or a_val % p == 0:
                continue
            ap = a_val * p
            if ap in b_map:
                d = int(b_map[ap] - f_val)
                diffs.append(d)
                if d < 0:
                    decreases.append({"a": int(a_val), "p": p, "F_a2": int(f_val), "F_ap2": int(b_map[ap]), "diff": d})
        add_stats[str(p)] = {
            "pairs_checked": len(diffs),
            "min_diff": int(min(diffs)) if diffs else None,
            "median_diff": float(np.median(diffs)) if diffs else None,
            "mean_diff": round(float(np.mean(diffs)), 3) if diffs else None,
            "decrease_count": len(decreases),
            "decrease_examples": decreases[:5],
        }
    probes["prime_addition_sensitivity_B"] = add_stats

    # 6. Check G(n) = first_failure_prime <= first_missing_prime in Dataset B (squarefree a^2)
    # Wait: for powerful n = a^2, every p in W(n) has p nmid a, so G(n) >= first_missing_prime!
    # Does G(n) == first_missing_prime almost always? Or when is G(n) > first_missing_prime?
    g_eq_fmp = int((df_b["first_failure_prime"] == df_b["first_missing_prime"]).sum())
    g_gt_fmp = df_b[df_b["first_failure_prime"] > df_b["first_missing_prime"]]
    g_lt_fmp = df_b[df_b["first_failure_prime"] < df_b["first_missing_prime"]]
    probes["G_vs_first_missing_prime_B"] = {
        "G_eq_fmp_count": g_eq_fmp,
        "G_eq_fmp_pct": round(100.0 * g_eq_fmp / len(df_b), 4),
        "G_gt_fmp_count": int(len(g_gt_fmp)),
        "G_lt_fmp_count": int(len(g_lt_fmp)),
        "G_gt_fmp_examples": g_gt_fmp.head(12)[["a", "omega", "first_missing_prime", "first_failure_prime", "failure_count"]].to_dict(orient="records"),
    }

    # 7. Check exponent-growth monotonicity in Dataset A: n powerful -> F(p*n) >= F(n) for p | n
    a_n = df_a["n"].astype(np.int64).to_numpy()
    a_f = df_a["failure_count"].to_numpy()
    a_pow = df_a["is_powerful"].to_numpy()
    a_f_map = dict(zip(a_n, a_f))
    mono_checked = 0
    mono_violations = 0
    for idx in range(len(a_n)):
        if a_pow[idx] == 1 and a_n[idx] <= 200_000:
            n_val = int(a_n[idx])
            for p in (2, 3, 5, 7):
                if n_val % p == 0 and (n_val * p) in a_f_map:
                    mono_checked += 1
                    if a_f_map[n_val * p] < a_f[idx]:
                        mono_violations += 1
    probes["powerful_exponent_monotonicity_A"] = {
        "checked": mono_checked,
        "violations": mono_violations,
    }

    out = REP_DIR / "hypothesis_probes.json"
    out.write_text(json.dumps(probes, indent=2), encoding="utf-8")
    print(f"Hypothesis probes saved to {out}")
    print("Dataset B min F for a >= 100, 10000, 100000:", probes["dataset_B_minimal_F"]["min_F_for_a_ge_100"], probes["dataset_B_minimal_F"]["min_F_for_a_ge_10000"], probes["dataset_B_minimal_F"]["min_F_for_a_ge_100000"])
    print("F(a^2) < omega(a) violations in B:", probes["test_F_ge_omega_in_B"]["violations_count"])
    print("Dataset A external_failure_count == 0:", probes["dataset_A_zero_external"]["count"])
    print("G(a^2) == first_missing_prime pct:", probes["G_vs_first_missing_prime_B"]["G_eq_fmp_pct"], "% | G > fmp:", probes["G_vs_first_missing_prime_B"]["G_gt_fmp_count"])
    print("Powerful exponent monotonicity violations:", mono_violations, "/", mono_checked)


if __name__ == "__main__":
    main()
