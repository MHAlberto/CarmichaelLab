"""EXP-003-D (Prachar omega*), EXP-003-E (Bernoulli denominators & Pomerance-Wagstaff fibers),
and EXP-003-F (Symbolic invariants, M12 rounding audit, Pratt-closed & deletion-valuation screening)."""
from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np
import pandas as pd
import sympy

ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")


def v2_series(s: pd.Series) -> np.ndarray:
    try:
        arr = s.astype(np.int64).to_numpy()
        lowbit = arr & (-arr)
        out = np.zeros(len(arr), dtype=np.int32)
        nz = lowbit > 0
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
        return np.array([(int(x) & -int(x)).bit_length() - 1 if int(x) > 0 else 0 for x in s], dtype=np.int32)


def spf_sieve(limit: int) -> np.ndarray:
    spf = np.arange(limit + 1, dtype=np.int32)
    for i in range(2, int(limit**0.5) + 1):
        if spf[i] == i:
            spf[i * i :: i] = np.minimum(spf[i * i :: i], i)
    return spf


def prime_factors_fast(n: int, spf: np.ndarray) -> list[int]:
    ps = []
    while n > 1:
        p = int(spf[n])
        ps.append(p)
        while n % p == 0:
            n //= p
    return ps


def bernoulli_denom_factors(m: int) -> list[int]:
    """Return sorted primes p such that (p-1) | m (von Staudt-Clausen for even m)."""
    if m <= 0:
        return []
    divs = sympy.divisors(m)
    return sorted(d + 1 for d in divs if sympy.isprime(d + 1))


def main() -> None:
    t0 = time.perf_counter()
    proc = ML_ROOT / "data" / "processed"

    cols_b = [
        "a", "phi", "log_n", "omega", "phi_tau", "phi_omega",
        "candidate_prime_count", "failure_count", "first_failure_prime",
        "computation_complete",
    ]
    df_b = pd.read_parquet(proc / "dataset_b.parquet", columns=cols_b)
    df_b = df_b[df_b["computation_complete"] == 1].reset_index(drop=True)

    cols_c = ["family"] + cols_b
    df_c = pd.read_parquet(proc / "dataset_c.parquet", columns=cols_c)
    df_c = df_c[df_c["computation_complete"] == 1].reset_index(drop=True)

    a_b = df_b["a"].astype(np.int64).to_numpy()
    f_b = df_b["failure_count"].astype(np.int64).to_numpy()
    om_b = df_b["omega"].astype(np.int64).to_numpy()
    om_star_b = df_b["candidate_prime_count"].astype(np.int64).to_numpy()
    phi_tau_b = df_b["phi_tau"].astype(np.float64).to_numpy()
    log_n_b = df_b["log_n"].astype(np.float64).to_numpy()

    # Exact identity check: F(a^2) == omega*(phi(a^2)) - omega(a) for all a >= 1
    id_err = int(np.sum(f_b != (om_star_b - om_b)))

    # ==================================================================
    # EXP-003-D: Prachar's shifted-prime divisor function omega*(m)
    # ==================================================================
    # Compute generic omega*(m) for all 1 <= m <= 500,000 via divisor sieve
    gen_lim = 500_000
    om_star_gen = np.zeros(gen_lim + 1, dtype=np.int32)
    for p in sympy.primerange(2, gen_lim + 2):
        step = p - 1
        om_star_gen[step::step] += 1
    m_vals = np.arange(1, gen_lim + 1)
    even_mask = (m_vals % 2) == 0

    # On Dataset B (a > 2), examine ratio omega*(phi(a^2)) / omega(a)
    gt2 = a_b > 2
    ratio_om = om_star_b[gt2] / om_b[gt2]
    idx_min_r = int(np.argmin(ratio_om))
    a_gt2 = a_b[gt2]
    f_gt2 = f_b[gt2]
    om_gt2 = om_b[gt2]
    oms_gt2 = om_star_b[gt2]

    # Top 15 smallest omega*(phi(a^2))/omega(a) for a > 2
    order_small = np.argsort(ratio_om)[:15]
    smallest_ratios = [
        {
            "a": int(a_gt2[i]),
            "omega_a": int(om_gt2[i]),
            "omega_star_phi_a2": int(oms_gt2[i]),
            "F_a2": int(f_gt2[i]),
            "ratio_omega_star_over_omega": float(ratio_om[i]),
        }
        for i in order_small
    ]

    # By omega(a), compare median omega*(phi(a^2)) vs omega(a)
    prachar_by_omega = {}
    for om in sorted(np.unique(om_b)):
        if om == 0:
            continue
        m = om_b == om
        prachar_by_omega[str(int(om))] = {
            "count": int(np.sum(m)),
            "min_omega_star": int(om_star_b[m].min()),
            "p01_omega_star": float(np.quantile(om_star_b[m], 0.01)),
            "median_omega_star": float(np.median(om_star_b[m])),
            "max_omega_star": int(om_star_b[m].max()),
            "min_ratio_over_omega": float(om_star_b[m].min() / om),
        }

    exp_d = {
        "exact_identity_F_eq_omega_star_minus_omega_errors_in_3M": id_err,
        "generic_omega_star_up_to_500k": {
            "mean_all": float(np.mean(om_star_gen[1:])),
            "mean_even": float(np.mean(om_star_gen[1:][even_mask])),
            "median_all": float(np.median(om_star_gen[1:])),
            "median_even": float(np.median(om_star_gen[1:][even_mask])),
            "max_value": int(om_star_gen[1:].max()),
            "arg_max": int(np.argmax(om_star_gen[1:]) + 1),
            "loglog_500k": float(math.log(math.log(gen_lim))),
        },
        "dataset_b_omega_star_phi_a2": {
            "mean": float(np.mean(om_star_b)),
            "median": float(np.median(om_star_b)),
            "max": int(om_star_b.max()),
            "min_ratio_for_a_gt_2": float(ratio_om[idx_min_r]),
            "arg_min_a": int(a_gt2[idx_min_r]),
            "smallest_15_ratios": smallest_ratios,
            "by_omega": prachar_by_omega,
        },
    }

    # ==================================================================
    # EXP-003-E: Bernoulli Denominators D_{phi(a^2)} & Pomerance-Wagstaff D-set
    # ==================================================================
    # 1. Exact orbits a_{k+1} = D_{phi(a_k^2)} for seeds
    orbits = {}
    for seed in [2, 3, 5, 6, 7, 10, 14, 15, 30, 42, 94]:
        cur_sup = sorted(sympy.factorint(seed).keys())
        steps = []
        for st in range(3):
            # Factor M(S) directly from p*(p-1) without ever factoring the giant product!
            fac_m: dict[int, int] = {}
            log10_m = 0.0
            for p in cur_sup:
                fac_m[p] = fac_m.get(p, 0) + 1
                for q, e in sympy.factorint(p - 1).items():
                    fac_m[q] = fac_m.get(q, 0) + e
                log10_m += math.log10(p) + math.log10(p - 1) if p > 1 else 0.0
            tau_m = 1
            for e in fac_m.values():
                tau_m *= (e + 1)
            if tau_m > 50_000 or log10_m > 16.0:
                steps.append({
                    "step": st,
                    "omega_ak": len(cur_sup),
                    "log10_ak": round(sum(math.log10(p) for p in cur_sup), 3),
                    "log10_phi_ak2": round(log10_m, 3),
                    "tau_phi_ak2": int(tau_m) if tau_m < 10**18 else f"~10^{math.log10(tau_m):.2f}",
                    "complete": False,
                })
                break
            m_val = 1
            for q, e in fac_m.items():
                m_val *= q ** e
            nxt_sup = bernoulli_denom_factors(m_val) if m_val > 1 else [2]
            steps.append({
                "step": st,
                "omega_ak": len(cur_sup),
                "ak_preview": int(math.prod(cur_sup)) if len(cur_sup) <= 6 else f"prod({len(cur_sup)} primes)",
                "log10_ak": round(sum(math.log10(p) for p in cur_sup), 3),
                "phi_ak2": int(m_val),
                "omega_next": len(nxt_sup),
                "F_ak2": len(nxt_sup) - len(cur_sup),
                "complete": True,
            })
            cur_sup = nxt_sup
        orbits[str(seed)] = steps

    # 2. Enumerate ALL Bernoulli denominators d in D with d <= 5,000,000!
    # By Pomerance-Wagstaff Prop. 1: d in D <=> d is squarefree, 6 | d, and D_{lambda(d)} == d!
    # Since 6 | d and d <= 5,000,000, check all squarefree multiples of 6 in Dataset B (or up to 500k fast)
    spf = spf_sieve(5_000_005)
    f_b_lut = np.full(5_000_005, -1, dtype=np.int32)
    f_b_lut[a_b] = f_b.astype(np.int32)

    bern_denoms = []
    # Check all squarefree multiples of 6 up to 500,000 completely (exact D_{lambda(a)} == a)
    # Wait: even faster! Generate D directly by enumerating even n up to some bound, OR test squarefree 6|a <= 200,000!
    small_test_primes = list(sympy.primerange(5, 200))
    sqf_6 = a_b[(a_b % 6 == 0) & (a_b <= 500_000)]
    for a_val in sqf_6:
        ps = prime_factors_fast(int(a_val), spf)
        lam = 1
        for p in ps:
            lam = math.lcm(lam, p - 1)
        # Fast exact necessary filter: if any small prime q nmid a_val has (q-1) | lam, reject immediately!
        rejected = False
        for q in small_test_primes:
            if (lam % (q - 1) == 0) and (a_val % q != 0):
                rejected = True
                break
        if rejected:
            continue
        # Check exact D_{lam} == a_val
        if lam <= gen_lim:
            if int(om_star_gen[lam]) == len(ps):
                phi_a2 = 1
                for p in ps:
                    phi_a2 *= p * (p - 1)
                bern_denoms.append({
                    "d": int(a_val),
                    "omega_d": len(ps),
                    "primes": ps,
                    "lambda_d": int(lam),
                    "multiplier_phi_over_lambda": int(phi_a2 // lam),
                    "F_d2": int(f_b_lut[a_val]),
                })
        else:
            divs = sympy.divisors(lam)
            cnt_p = sum(1 for d in divs if sympy.isprime(d + 1))
            if cnt_p == len(ps):
                phi_a2 = 1
                for p in ps:
                    phi_a2 *= p * (p - 1)
                bern_denoms.append({
                    "d": int(a_val),
                    "omega_d": len(ps),
                    "primes": ps,
                    "lambda_d": int(lam),
                    "multiplier_phi_over_lambda": int(phi_a2 // lam),
                    "F_d2": int(f_b_lut[a_val]),
                })

    # 3. Also enumerate ALL Pratt-closed squarefree integers a <= 5,000,000! (Section 7)
    # a is Pratt-closed iff for every p | a and q | (p-1), q | a (equivalently rad(phi(a)) | a)!
    pratt_closed_list = []
    # Quick exact sieve: mark all a in Dataset B where every p|a has rad(p-1) | a
    rad_pm1 = np.ones(5_000_005, dtype=np.int64)
    for p in sympy.primerange(2, 5_000_000):
        # compute rad(p-1)
        x = p - 1
        r = 1
        while x > 1:
            q = int(spf[x])
            r *= q
            while x % q == 0:
                x //= q
        rad_pm1[p] = r

    for a_val in a_b:
        if a_val == 1:
            pratt_closed_list.append({"a": 1, "omega": 0, "F_a2": int(f_b_lut[1]), "satisfies_del_val": True})
            continue
        if a_val % 2 != 0:
            continue  # Any nonempty Pratt-closed set must contain 2!
        # Check every p | a_val has rad(p-1) | a_val
        x = int(a_val)
        ok = True
        ps = []
        while x > 1:
            p = int(spf[x])
            if a_val % rad_pm1[p] != 0:
                ok = False
                break
            ps.append(p)
            x //= p
        if ok:
            # Also check Deletion-Lemma Valuation Constraint (ML-LEM-006):
            # forall q in ps, forall p in ps: 2*v_q(p-1) <= 1 + sum_{l in ps} v_q(l-1)
            del_ok = True
            for q in ps:
                vals = []
                for p in ps:
                    v = 0
                    t = p - 1
                    while t % q == 0:
                        v += 1
                        t //= q
                    vals.append(v)
                tot_vq = 1 + sum(vals)
                if 2 * max(vals) > tot_vq:
                    del_ok = False
                    break
            pratt_closed_list.append({
                "a": int(a_val),
                "omega": len(ps),
                "primes": ps,
                "F_a2": int(f_b_lut[a_val]),
                "satisfies_del_val": del_ok,
            })

    pratt_del_ok = [x for x in pratt_closed_list if x["satisfies_del_val"] and x["a"] > 2]
    pratt_gt2 = [x for x in pratt_closed_list if x["a"] > 2]

    exp_e = {
        "bernoulli_orbits": orbits,
        "bernoulli_denominators_up_to_500k": {
            "count": len(bern_denoms),
            "min_F_d2": min(x["F_d2"] for x in bern_denoms) if bern_denoms else None,
            "max_F_d2": max(x["F_d2"] for x in bern_denoms) if bern_denoms else None,
            "median_F_d2": float(np.median([x["F_d2"] for x in bern_denoms])) if bern_denoms else None,
            "first_20": bern_denoms[:20],
            "smallest_F_10": sorted(bern_denoms, key=lambda x: (x["F_d2"], x["d"]))[:10],
        },
    }

    # ==================================================================
    # EXP-003-F: Rounding audit of M12 + Pratt-closed / Deletion-Valuation Screening + Rational Envelopes
    # ==================================================================
    v2_b = v2_series(df_b["phi"])
    te_b = phi_tau_b * (v2_b / (v2_b + 1.0))
    vb = te_b > 0
    x1_b = np.log(te_b[vb])
    x2_b = np.log(log_n_b[vb] + 1.0)
    y_b = np.log(f_b[vb].astype(np.float64))

    # Filter Dataset C strictly disjoint from Dataset B
    b_a_set = set(df_b["a"].astype(str).tolist())
    df_c_ood = df_c[~df_c["a"].astype(str).isin(b_a_set)].reset_index(drop=True)
    v2_c = v2_series(df_c_ood["phi"])
    te_c = df_c_ood["phi_tau"].astype(np.float64).to_numpy() * (v2_c / (v2_c + 1.0))
    vc = te_c > 0
    x1_c = np.log(te_c[vc])
    x2_c = np.log(df_c_ood["log_n"].astype(np.float64).to_numpy()[vc] + 1.0)
    y_c = np.log(df_c_ood["failure_count"].astype(np.float64).to_numpy()[vc])

    # Load exact unrounded admissible M12 (b1 <= 1.0) from models_v2_summary.json
    m2 = json.loads((ML_ROOT / "reports" / "models_v2_summary.json").read_text(encoding="utf-8"))
    env_info = m2["models"]["12_exact_lower_envelope_lp"]
    b0_exact = math.log(env_info["const_C"])
    b1_exact = env_info["exp_tau_even"]
    b2_exact = env_info["exp_logn_plus_1"]

    # Audit unrounded and conservatively rounded admissible coefficients (b1 <= 1.0)
    def audit_bound(b0: float, b1: float, b2: float) -> dict:
        mb = y_b - (b0 + b1 * x1_b + b2 * x2_b)
        mc = y_c - (b0 + b1 * x1_c + b2 * x2_c)
        return {
            "b0": b0, "C": math.exp(b0), "b1": b1, "b2": b2,
            "viol_B_3M": int(np.sum(mb < 0.0)),
            "min_margin_log_B": float(mb.min()),
            "arg_min_a_B": int(a_b[vb][int(np.argmin(mb))]),
            "viol_C_OOD_disjoint": int(np.sum(mc < 0.0)),
            "ood_disjoint_rows": int(len(y_c)),
            "min_margin_log_C": float(mc.min()),
            "median_ratio_F_over_bound_B": float(np.median(np.exp(mb))),
        }

    # Test clean admissible rational-exponent lower bounds (beta <= 1.0, since F(n) <= tau(phi(n)) forbids beta > 1)
    rational_audits = {}
    for label, b1_r, b2_r in [
        ("exp_1_minus1", 1.0, -1.0),
        ("exp_1_minus3_2", 1.0, -1.5),
        ("exp_3_4_minus1", 0.75, -1.0),
        ("exp_1_minus2", 1.0, -2.0),
    ]:
        # Tightest constant C with 0 violations on B
        b0_r = float(np.min(y_b - (b1_r * x1_b + b2_r * x2_b))) - 1e-9
        rational_audits[label] = audit_bound(b0_r, b1_r, b2_r)

    b0_cons = math.floor(b0_exact * 1000.0) / 1000.0
    b1_cons = math.floor(b1_exact * 10000.0) / 10000.0
    b2_cons = math.floor(b2_exact * 10000.0) / 10000.0
    exp_f = {
        "m12_unrounded_audit": audit_bound(b0_exact, b1_exact, b2_exact),
        "m12_conservative_rounded_audit": audit_bound(b0_cons, b1_cons, b2_cons),
        "rational_exponent_envelopes": rational_audits,
        "pratt_closed_screening_up_to_5M": {
            "total_squarefree_a_up_to_5M": int(len(df_b)),
            "pratt_closed_count": len(pratt_closed_list),
            "pratt_closed_gt_2_count": len(pratt_gt2),
            "pratt_closed_and_deletion_val_ok_gt_2_count": len(pratt_del_ok),
            "min_F_on_pratt_closed_gt_2": min(x["F_a2"] for x in pratt_gt2) if pratt_gt2 else None,
            "min_F_on_pratt_closed_and_del_ok_gt_2": min(x["F_a2"] for x in pratt_del_ok) if pratt_del_ok else None,
            "pratt_closed_smallest_F_15": sorted(pratt_gt2, key=lambda x: (x["F_a2"], x["a"]))[:15],
            "pratt_del_ok_smallest_F_15": sorted(pratt_del_ok, key=lambda x: (x["F_a2"], x["a"]))[:15],
        },
    }

    full = {
        "elapsed_seconds": round(time.perf_counter() - t0, 2),
        "exp_003_d_prachar": exp_d,
        "exp_003_e_bernoulli": exp_e,
        "exp_003_f_invariants_and_audits": exp_f,
    }
    out_path = ML_ROOT / "reports" / "exp003_def_python.json"
    out_path.write_text(json.dumps(full, indent=2), encoding="utf-8")
    print(f"Saved {out_path} in {full['elapsed_seconds']}s")
    print(json.dumps({
        "D_identity_errors": id_err,
        "D_min_ratio": exp_d["dataset_b_omega_star_phi_a2"]["min_ratio_for_a_gt_2"],
        "D_arg_min_a": exp_d["dataset_b_omega_star_phi_a2"]["arg_min_a"],
        "E_bern_denoms_500k": exp_e["bernoulli_denominators_up_to_500k"]["count"],
        "E_bern_min_F": exp_e["bernoulli_denominators_up_to_500k"]["min_F_d2"],
        "F_m12_unrounded_viol_B_C": (exp_f["m12_unrounded_audit"]["viol_B_3M"], exp_f["m12_unrounded_audit"]["viol_C_OOD_disjoint"]),
        "F_m12_cons_viol_B_C": (exp_f["m12_conservative_rounded_audit"]["viol_B_3M"], exp_f["m12_conservative_rounded_audit"]["viol_C_OOD_disjoint"]),
        "F_pratt_closed_5M": exp_f["pratt_closed_screening_up_to_5M"]["pratt_closed_count"],
        "F_pratt_del_ok_5M": exp_f["pratt_closed_screening_up_to_5M"]["pratt_closed_and_deletion_val_ok_gt_2_count"],
        "F_pratt_min_F": exp_f["pratt_closed_screening_up_to_5M"]["min_F_on_pratt_closed_gt_2"],
    }, indent=2))


if __name__ == "__main__":
    main()
