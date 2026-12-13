"""PomeranceML Iteration 002 — Battery of 12 Arithmetic Mini-Properties (ML-PROP-01 .. ML-PROP-12)."""
from __future__ import annotations

import json
import math
import time
from pathlib import Path
import numpy as np
import pandas as pd
import sympy

ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")


def v2_int(x: int) -> int:
    if x <= 0:
        return 0
    return (x & -x).bit_length() - 1


def v2_series_u64(s: pd.Series) -> np.ndarray:
    """Fast 2-adic valuation for integer string series (handles both <=64-bit and BigInt)."""
    # Try int64 first for speed on Datasets A and B
    try:
        arr = s.astype(np.int64).to_numpy()
        # Vectorized trailing zero count via (x & -x).bit_length() - 1 using log2 of power of two
        lowbit = arr & (-arr)
        out = np.zeros(len(arr), dtype=np.int32)
        nz = lowbit > 0
        # Exact via float64 frexp for powers of 2 up to 2^52, exact fallback for > 2^52
        big = lowbit >= (1 << 52)
        small = nz & (~big)
        _, exp = np.frexp(lowbit[small].astype(np.float64))
        out[small] = exp - 1
        if np.any(big):
            for idx in np.flatnonzero(big):
                val = int(arr[idx])
                out[idx] = (val & -val).bit_length() - 1
        return out
    except OverflowError:
        return np.array([v2_int(int(x)) for x in s], dtype=np.int32)


def run_mini_properties() -> dict:
    t0 = time.perf_counter()
    proc = ML_ROOT / "data" / "processed"

    cols_a = [
        "n", "phi", "log_n", "omega", "big_omega", "phi_tau", "phi_omega",
        "is_squarefree", "is_powerful", "first_missing_prime",
        "failure_count", "first_failure_prime", "external_failure_count",
        "internal_failure_count", "computation_complete",
    ]
    cols_b = [
        "a", "n", "phi", "log_n", "omega", "phi_tau", "phi_omega",
        "smallest_prime", "largest_prime", "prime_prefix_length",
        "first_missing_prime", "failure_count", "first_failure_prime",
        "external_failure_count", "computation_complete",
    ]
    cols_c = [
        "family", "a", "phi", "log_n", "omega", "phi_tau", "phi_omega",
        "first_missing_prime", "failure_count", "first_failure_prime",
        "external_failure_count", "computation_complete",
    ]

    df_a = pd.read_parquet(proc / "dataset_a.parquet", columns=cols_a)
    df_a = df_a[df_a["computation_complete"] == 1].reset_index(drop=True)
    df_b = pd.read_parquet(proc / "dataset_b.parquet", columns=cols_b)
    df_b = df_b[df_b["computation_complete"] == 1].reset_index(drop=True)
    df_c = pd.read_parquet(proc / "dataset_c.parquet", columns=cols_c)
    df_c = df_c[df_c["computation_complete"] == 1].reset_index(drop=True)

    a_int = df_b["a"].astype(np.int64).to_numpy()
    f_b = df_b["failure_count"].astype(np.int64).to_numpy()
    omega_b = df_b["omega"].astype(np.int64).to_numpy()
    phi_tau_b = df_b["phi_tau"].astype(np.float64).to_numpy()
    log_n_b = df_b["log_n"].astype(np.float64).to_numpy()

    # Fast lookup array F_B[a] for a <= 5_000_000 (0 means non-squarefree)
    max_a = int(a_int.max())
    f_b_lut = np.full(max_a + 1, -1, dtype=np.int32)
    f_b_lut[a_int] = f_b.astype(np.int32)

    out: dict = {
        "counts": {
            "dataset_a_complete": int(len(df_a)),
            "dataset_b_complete": int(len(df_b)),
            "dataset_c_complete": int(len(df_c)),
            "total_complete": int(len(df_a) + len(df_b) + len(df_c)),
            "max_a_in_b": max_a,
        }
    }

    # ------------------------------------------------------------------
    # P1: Refutation & rescue of ML-HYP-002: F((ap)^2) - F(a^2) for odd primes p
    # ------------------------------------------------------------------
    # First: inspect a = 442082 explicitly
    fac_442082 = sympy.factorint(442082)
    p1_442082 = {"a": 442082, "factorization": {str(k): int(v) for k, v in fac_442082.items()}, "chain": []}
    odd_ps = sorted(p for p in fac_442082 if p > 2)
    cur = 2
    p1_442082["chain"].append({"a": cur, "F": int(f_b_lut[cur])})
    for p in odd_ps:
        nxt = cur * p
        p1_442082["chain"].append({
            "added_prime": int(p),
            "a": int(nxt),
            "F_before": int(f_b_lut[cur]),
            "F_after": int(f_b_lut[nxt]),
            "delta": int(f_b_lut[nxt] - f_b_lut[cur]),
        })
        cur = nxt

    # Systematic test for small odd primes p in {3,5,7,11,13,17,19,23,29,31} and larger odd primes
    p1_by_prime = {}
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 101, 257, 467, 1009]:
        limit_a = max_a // p
        cand_a = a_int[a_int <= limit_a]
        cand_a = cand_a[(cand_a % p) != 0]
        if len(cand_a) == 0:
            continue
        deltas = f_b_lut[cand_a * p] - f_b_lut[cand_a]
        le0 = int(np.sum(deltas <= 0))
        lt0 = int(np.sum(deltas < 0))
        first_le0 = None
        if le0 > 0:
            idx = int(np.flatnonzero(deltas <= 0)[0])
            a0 = int(cand_a[idx])
            first_le0 = {"a": a0, "ap": a0 * p, "F_a": int(f_b_lut[a0]), "F_ap": int(f_b_lut[a0 * p]), "delta": int(deltas[idx])}
        p1_by_prime[str(p)] = {
            "pairs_tested": int(len(cand_a)),
            "min_delta": int(deltas.min()),
            "median_delta": float(np.median(deltas)),
            "count_delta_le_0": le0,
            "count_delta_lt_0": lt0,
            "first_le_0": first_le0,
        }
    out["P1_odd_prime_insertion"] = {
        "a_442082_dissection": p1_442082,
        "by_prime": p1_by_prime,
    }

    # ------------------------------------------------------------------
    # P2: G(a^2) == first_missing_prime(a) across all ~3.04M Dataset B rows
    # ------------------------------------------------------------------
    eq_mask = df_b["first_failure_prime"].to_numpy() == df_b["first_missing_prime"].to_numpy()
    p2_exceptions = int(np.sum(~eq_mask))
    p2_examples = []
    if p2_exceptions > 0:
        ex_df = df_b[~eq_mask].head(10)
        p2_examples = ex_df[["a", "first_missing_prime", "first_failure_prime", "failure_count"]].to_dict(orient="records")
    # Also check Dataset C
    eq_c = df_c["first_failure_prime"].to_numpy() == df_c["first_missing_prime"].to_numpy()
    out["P2_G_equals_first_missing_prime"] = {
        "dataset_b_total": int(len(df_b)),
        "dataset_b_matches": int(np.sum(eq_mask)),
        "dataset_b_exceptions": p2_exceptions,
        "dataset_b_rate": float(np.mean(eq_mask)),
        "dataset_b_examples": p2_examples,
        "dataset_c_total": int(len(df_c)),
        "dataset_c_matches": int(np.sum(eq_c)),
        "dataset_c_exceptions": int(np.sum(~eq_c)),
    }

    # ------------------------------------------------------------------
    # P3: E(n) == 0 (zero external witnesses) in Dataset A up to 5,000,000
    # ------------------------------------------------------------------
    e0_a = df_a[df_a["external_failure_count"] == 0]
    e0_b = df_b[df_b["external_failure_count"] == 0]
    out["P3_zero_external_witnesses"] = {
        "dataset_a_count": int(len(e0_a)),
        "dataset_a_n_values": [int(x) for x in e0_a["n"].tolist()],
        "dataset_b_count": int(len(e0_b)),
        "dataset_b_a_values": [int(x) for x in e0_b["a"].tolist()],
    }

    # ------------------------------------------------------------------
    # P4: ML-HYP-001: F(n) == 1 <=> n in {1, 2, 4}
    # ------------------------------------------------------------------
    f1_a = df_a[df_a["failure_count"] == 1]["n"].astype(int).tolist()
    f1_b = df_b[df_b["failure_count"] == 1]["n"].astype(int).tolist()
    f1_c = df_c[df_c["failure_count"] == 1]["a"].tolist()
    out["P4_F_equals_1_uniqueness"] = {
        "dataset_a_n": f1_a,
        "dataset_b_n": f1_b,
        "dataset_c_a": f1_c[:20],
        "dataset_c_count": int(len(f1_c)),
        "holds_in_all_8M": (f1_a == [1, 2, 4] and f1_b == [1, 4]),
    }

    # ------------------------------------------------------------------
    # P5: Anatomy of F(n) == 2 and min F(a^2) by omega(a)
    # ------------------------------------------------------------------
    f2_a = df_a[df_a["failure_count"] == 2]
    f2_b = df_b[df_b["failure_count"] == 2]
    min_by_omega = {}
    for om in sorted(df_b["omega"].unique()):
        sub = df_b[df_b["omega"] == om]
        idx_min = int(sub["failure_count"].idxmin())
        row = df_b.loc[idx_min]
        min_by_omega[str(int(om))] = {
            "count": int(len(sub)),
            "min_F": int(row["failure_count"]),
            "arg_min_a": int(row["a"]),
            "median_F": float(sub["failure_count"].median()),
            "p01_F": float(sub["failure_count"].quantile(0.01)),
        }
    out["P5_F_eq_2_and_min_by_omega"] = {
        "dataset_a_F2_count": int(len(f2_a)),
        "dataset_a_F2_first15": [int(x) for x in f2_a["n"].head(15).tolist()],
        "dataset_b_F2_count": int(len(f2_b)),
        "dataset_b_F2_by_omega": {str(k): int(v) for k, v in f2_b["omega"].value_counts().sort_index().items()},
        "dataset_b_F2_omega_ge_3_examples": [
            {"a": int(r["a"]), "omega": int(r["omega"]), "phi_tau": int(r["phi_tau"]), "F": int(r["failure_count"])}
            for _, r in f2_b[f2_b["omega"] >= 3].head(20).iterrows()
        ],
        "min_F_by_omega_B": min_by_omega,
    }

    # ------------------------------------------------------------------
    # P6: Asymptotic stability of ML-HYP-003: F(a^2)*(log(a^2)+2)/tau(phi(a^2))
    # ------------------------------------------------------------------
    ratio_b = f_b * (log_n_b + 2.0) / phi_tau_b
    decades = [
        ("1..1e4", (a_int >= 1) & (a_int <= 10_000)),
        ("1e4..1e5", (a_int > 10_000) & (a_int <= 100_000)),
        ("1e5..1e6", (a_int > 100_000) & (a_int <= 1_000_000)),
        ("1e6..5e6", (a_int > 1_000_000) & (a_int <= 5_000_000)),
    ]
    p6_dec = {}
    for label, m in decades:
        r_sub = ratio_b[m]
        idx_min = int(np.argmin(r_sub))
        a_sub = a_int[m]
        p6_dec[label] = {
            "count": int(np.sum(m)),
            "min_ratio": float(r_sub[idx_min]),
            "arg_min_a": int(a_sub[idx_min]),
            "p001_ratio": float(np.quantile(r_sub, 0.001)),
            "median_ratio": float(np.median(r_sub)),
        }
    out["P6_hyp003_stability_by_decade"] = p6_dec

    # ------------------------------------------------------------------
    # P7: Exact even-divisor variable tau_even(phi(n)) = v2/(v2+1) * tau(phi)
    # ------------------------------------------------------------------
    v2_phi_b = v2_series_u64(df_b["phi"])
    tau_even_b = phi_tau_b * (v2_phi_b / (v2_phi_b + 1.0))
    valid_te = tau_even_b > 0
    ratio_te = f_b[valid_te] * (log_n_b[valid_te] + 2.0) / tau_even_b[valid_te]
    corr_tau = float(np.corrcoef(np.log(phi_tau_b[valid_te]), np.log(f_b[valid_te]))[0, 1])
    corr_tau_even = float(np.corrcoef(np.log(tau_even_b[valid_te]), np.log(f_b[valid_te]))[0, 1])
    idx_te_min = int(np.argmin(ratio_te))
    out["P7_tau_even_phi"] = {
        "pearson_logF_logTau": corr_tau,
        "pearson_logF_logTauEven": corr_tau_even,
        "min_ratio_F_logn2_over_tauEven": float(ratio_te[idx_te_min]),
        "arg_min_a": int(a_int[valid_te][idx_te_min]),
        "median_ratio_tauEven": float(np.median(ratio_te)),
    }

    # ------------------------------------------------------------------
    # P8: Prime-power monotonicity F(p^k) for k >= 2 in Dataset A
    # ------------------------------------------------------------------
    f_a_lut = np.zeros(len(df_a) + 1, dtype=np.int32)
    f_a_lut[df_a["n"].astype(np.int64).to_numpy()] = df_a["failure_count"].astype(np.int32).to_numpy()
    max_n_a = len(df_a)
    stagnations = []
    decreases = []
    tested_pp = 0
    for p in sympy.primerange(2, 2240):
        pk = p * p
        k = 2
        while pk * p <= max_n_a:
            tested_pp += 1
            d = int(f_a_lut[pk * p] - f_a_lut[pk])
            if d < 0:
                decreases.append({"p": int(p), "k": k, "F_pk": int(f_a_lut[pk]), "F_pk1": int(f_a_lut[pk * p])})
            elif d == 0 and len(stagnations) < 25:
                stagnations.append({"p": int(p), "k": k, "F": int(f_a_lut[pk])})
            pk *= p
            k += 1
    out["P8_prime_power_monotonicity"] = {
        "transitions_tested": tested_pp,
        "decreases": len(decreases),
        "stagnation_examples": stagnations,
    }

    # ------------------------------------------------------------------
    # P9: Safe primes in Dataset C adversarial families vs standard families
    # ------------------------------------------------------------------
    fam_stats = {}
    for fam, grp in df_c.groupby("family"):
        fam_stats[str(fam)] = {
            "count": int(len(grp)),
            "min_F": int(grp["failure_count"].min()),
            "p05_F": float(grp["failure_count"].quantile(0.05)),
            "median_F": float(grp["failure_count"].median()),
            "median_phi_tau": float(grp["phi_tau"].median()),
        }
    out["P9_adversarial_safe_primes_C"] = fam_stats

    # ------------------------------------------------------------------
    # P10: Unconditional prime-prefix closure chain (LEM-010 / HYP-001)
    # Find largest consecutive prime prefix where r-1 | phi((prod_{l<r} l)^2)
    # ------------------------------------------------------------------
    primes_small = list(sympy.primerange(2, 500))
    prefix_chain = []
    first_break = None
    phi_prefix_fac: dict[int, int] = {}
    for idx, r in enumerate(primes_small):
        # Check if r - 1 divides phi((prod_{l < r} l)^2)
        rm1_fac = sympy.factorint(r - 1) if r > 2 else {}
        divides = all(phi_prefix_fac.get(q, 0) >= e for q, e in rm1_fac.items())
        if divides:
            prefix_chain.append(int(r))
        else:
            if first_break is None:
                missing_factors = {str(q): {"needed": int(e), "have": int(phi_prefix_fac.get(q, 0))} for q, e in rm1_fac.items() if phi_prefix_fac.get(q, 0) < e}
                first_break = {"r": int(r), "r_minus_1": int(r - 1), "missing_prime_powers": missing_factors}
        # Multiply phi_prefix by r * (r - 1)
        phi_prefix_fac[r] = phi_prefix_fac.get(r, 0) + 1
        for q, e in rm1_fac.items():
            phi_prefix_fac[q] = phi_prefix_fac.get(q, 0) + e
    # Count how many primes < 500 fail r-1 | phi(prefix^2)
    out["P10_unconditional_prefix_chain"] = {
        "first_break": first_break,
        "consecutive_forced_prefix_length": int(primes_small.index(first_break["r"])) if first_break else len(primes_small),
        "consecutive_forced_primes": primes_small[: primes_small.index(first_break["r"])] if first_break else primes_small,
        "total_forced_below_500": len(prefix_chain),
        "total_primes_below_500": len(primes_small),
    }

    # ------------------------------------------------------------------
    # P11: ML-FAIL-001: Growth of violations of F(a^2) >= omega(a) up to a = 5M
    # ------------------------------------------------------------------
    viol_mask = f_b < omega_b
    v_df = df_b[viol_mask]
    out["P11_F_lt_omega_violations"] = {
        "total_violations_up_to_5M": int(len(v_df)),
        "by_omega": {str(k): int(v) for k, v in v_df["omega"].value_counts().sort_index().items()},
        "first_15": [
            {"a": int(r["a"]), "omega": int(r["omega"]), "F": int(r["failure_count"]), "phi_tau": int(r["phi_tau"])}
            for _, r in v_df.head(15).iterrows()
        ],
    }

    # ------------------------------------------------------------------
    # P12: ML-LEM-002 strict vs zero gain F(pn) - F(n) for powerful n <= 5M
    # ------------------------------------------------------------------
    pow_n = df_a[df_a["is_powerful"] == 1]["n"].astype(np.int64).to_numpy()
    lem2_tested = 0
    lem2_viol = 0
    lem2_zero_gain = 0
    lem2_zero_examples = []
    for n in pow_n:
        if n <= 1:
            continue
        fac = sympy.factorint(int(n))
        for p in fac:
            if n * p <= max_n_a:
                lem2_tested += 1
                d = int(f_a_lut[n * p] - f_a_lut[n])
                if d < 0:
                    lem2_viol += 1
                elif d == 0:
                    lem2_zero_gain += 1
                    if len(lem2_zero_examples) < 15:
                        lem2_zero_examples.append({"n": int(n), "p": int(p), "pn": int(n * p), "F": int(f_a_lut[n])})
    out["P12_powerful_monotonicity_gain"] = {
        "transitions_tested": lem2_tested,
        "violations": lem2_viol,
        "zero_gain_count": lem2_zero_gain,
        "strict_gain_rate": float(1.0 - lem2_zero_gain / max(1, lem2_tested)),
        "zero_gain_examples": lem2_zero_examples,
    }

    out["elapsed_seconds"] = round(time.perf_counter() - t0, 2)
    out_path = ML_ROOT / "reports" / "mini_properties_v2.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved 12 mini-properties report to {out_path} in {out['elapsed_seconds']}s")
    return out


if __name__ == "__main__":
    res = run_mini_properties()
    print(json.dumps({
        "counts": res["counts"],
        "P1_442082": res["P1_odd_prime_insertion"]["a_442082_dissection"],
        "P2": res["P2_G_equals_first_missing_prime"],
        "P3": res["P3_zero_external_witnesses"],
        "P4": res["P4_F_equals_1_uniqueness"],
        "P7": res["P7_tau_even_phi"],
        "P10_first_break": res["P10_unconditional_prefix_chain"]["first_break"],
        "P11_total": res["P11_F_lt_omega_violations"]["total_violations_up_to_5M"],
    }, indent=2))
