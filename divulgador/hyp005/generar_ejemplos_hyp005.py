"""Exact computational laboratory for Mario's formal treatise on HYP-005."""
from __future__ import annotations

import json
import math
import time
from pathlib import Path
import sympy

OUT_DIR = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\divulgador\hyp005")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def max_prime_power_dividing(n: int) -> int:
    """Return B(n) = max({1} U {r^e : r^e || n})."""
    if n <= 1:
        return 1
    fac = sympy.factorint(n)
    return max(r**e for r, e in fac.items())


def valuation(n: int, q: int) -> int:
    v = 0
    while n > 0 and n % q == 0:
        v += 1
        n //= q
    return v


def fmt_fac(n: int) -> str:
    if n <= 1:
        return "1"
    fac = sympy.factorint(n)
    parts = []
    for p in sorted(fac):
        e = fac[p]
        parts.append(f"{p}^{e}" if e > 1 else f"{p}")
    return " * ".join(parts)


def find_min_cert_short(q: int, a: int) -> dict | None:
    """Find smallest prime p = 1 + q^j * k with j = ceil(a/2), 2 | k, q nmid k, 1 <= k < q^a.
    Notice since j < a and k < q^a, automatically B(p-1) = max(q^j, B(k)) < q^a and a <= 2j!"""
    Q = q**a
    j = (a + 1) // 2
    qj = q**j
    # Search even k < Q with q nmid k
    for k in range(2, Q, 2):
        if k % q == 0:
            continue
        p = 1 + qj * k
        if sympy.isprime(p):
            B = max_prime_power_dividing(p - 1)
            assert B < Q and a <= 2 * j and (p - 1) % qj == 0
            return {
                "q": q, "a": a, "Q": Q, "j": j, "k": k, "p": p,
                "B": B, "p_minus_1_fac": fmt_fac(p - 1),
                "a_interval": [a_min_for(q, B), 2 * valuation(p - 1, q)],
            }
    return None


def a_min_for(q: int, B: int) -> int:
    e = 2
    while q**e <= B:
        e += 1
    return e


def count_certs_short_a2(q: int) -> tuple[int, int, int]:
    """For a=2 (Q=q^2, j=1): return (count_short, min_k, min_p) over even k < q^2, q nmid k."""
    Q = q * q
    cnt = 0
    min_k = 0
    min_p = 0
    for k in range(2, Q, 2):
        if k % q == 0:
            continue
        p = 1 + q * k
        if sympy.isprime(p):
            cnt += 1
            if min_k == 0:
                min_k = k
                min_p = p
    return cnt, min_k, min_p


def main() -> None:
    t0 = time.perf_counter()

    # 1. Detailed table for odd primes 3 <= q <= 97 and a in {2, 3, 4, 5, 6, 7}
    primes_small = list(sympy.primerange(3, 100))
    table_qa = []
    for q in primes_small:
        row = {"q": q, "exponents": {}}
        for a in (2, 3, 4, 5, 6, 7):
            c = find_min_cert_short(q, a)
            row["exponents"][str(a)] = c
        table_qa.append(row)

    # 2. Scan a=2 across ALL odd primes 3 <= q <= 10,000 (1,228 primes!)
    primes_10k = list(sympy.primerange(3, 10_000))
    hardest_a2 = []
    a2_failures = 0
    for q in primes_10k:
        c = find_min_cert_short(q, 2)
        if c is None:
            a2_failures += 1
        else:
            hardest_a2.append((c["k"], c["k"] / q, q, c["p"], c["B"]))
    hardest_a2_by_k = sorted(hardest_a2, key=lambda x: -x[0])[:12]
    hardest_a2_by_ratio = sorted(hardest_a2, key=lambda x: -x[1])[:12]

    # Exact short-regime counts for primes 3 <= q <= 199 in a=2
    a2_counts = []
    for q in sympy.primerange(3, 200):
        cnt, mk, mp = count_certs_short_a2(q)
        a2_counts.append({"q": q, "Q": q * q, "short_certs": cnt, "min_k": mk, "min_p": mp})

    # 3. Scan a=3 across ALL odd primes 3 <= q <= 5,000 (668 primes!)
    primes_5k = list(sympy.primerange(3, 5_000))
    hardest_a3 = []
    a3_failures = 0
    for q in primes_5k:
        c = find_min_cert_short(q, 3)
        if c is None:
            a3_failures += 1
        else:
            hardest_a3.append((c["k"], c["k"] / q, q, c["p"], c["B"]))
    hardest_a3_by_k = sorted(hardest_a3, key=lambda x: -x[0])[:12]

    # 4. Product-regime examples for a=2 (k >= q^2 but B(k) < q^2, q nmid k, 2 | k)
    product_examples = []
    for q in (3, 5, 7, 11):
        Q = q * q
        found = []
        # Enumerate even k in [Q+1, 20*Q] with q nmid k and B(k) < Q
        for k in range(Q + (1 if Q % 2 == 1 else 2), min(30 * Q, 6000), 2):
            if k % q == 0:
                continue
            B = max_prime_power_dividing(k)
            if B < Q:
                p = 1 + q * k
                if sympy.isprime(p):
                    found.append({"q": q, "Q": Q, "k": k, "k_fac": fmt_fac(k), "B": B, "p": p})
                    if len(found) >= 5:
                        break
        product_examples.append({"q": q, "Q": Q, "examples": found})

    # 5. LEM-038 simultaneous exponent-interval examples for q in {3, 5, 7}
    lem38_examples = []
    for q in (3, 5, 7):
        ex_q = []
        for p in sympy.primerange(3, 1200):
            j = valuation(p - 1, q)
            if j == 0:
                continue
            B = max_prime_power_dividing(p - 1)
            amin = a_min_for(q, B)
            amax = 2 * j
            covered = list(range(amin, amax + 1)) if amin <= amax else []
            if len(covered) >= 2 or (p in (7, 13, 19, 31, 37, 73, 109, 163, 211, 271, 487, 541, 757)):
                ex_q.append({
                    "q": q, "p": p, "p_minus_1_fac": fmt_fac(p - 1),
                    "j": j, "B": B, "a_min": amin, "a_max": amax, "covered": covered,
                })
                if len(ex_q) >= 12:
                    break
        lem38_examples.append({"q": q, "examples": ex_q})

    # 6. Explicit FAIL-006 (LEM-015) constructions: smallest prime q == 1 mod (K+1)!
    fail006_examples = []
    for K in (2, 3, 4, 5, 6, 8, 10):
        M = math.factorial(K + 1)
        m = 1
        while not sympy.isprime(1 + m * M):
            m += 1
        q = 1 + m * M
        kills = [{"k": k, "divisor": k + 1, "val_j1": 1 + k * q, "val_j2": 1 + k * q * q} for k in range(1, min(K, 6) + 1)]
        fail006_examples.append({"K": K, "factorial": M, "smallest_q": q, "sample_kills": kills})

    # 7. Exact verification of all milestone counterexamples
    r_astra, ell_astra = 308762765398657, 18679
    ds_astra = [2**i * 3**j * z for i in range(10) for j in range(19) if i == 9 or j == 18 for z in (1, ell_astra, r_astra, ell_astra * r_astra)]
    verifications = {
        "mixed_swap_carmichael": {
            "n1": 3261636, "n2": 2355626,
            "phi_n1": int(sympy.totient(3261636)), "phi_n2": int(sympy.totient(2355626)),
            "fac_n1": fmt_fac(3261636), "fac_n2": fmt_fac(2355626),
        },
        "astra_mldrop_b": {
            "b": 2 * r_astra, "r": r_astra, "ell": ell_astra,
            "r_is_prime": bool(sympy.isprime(r_astra)),
            "ell_is_prime": bool(sympy.isprime(ell_astra)),
            "new_divisors_count": len(set(ds_astra)),
            "all_112_composite": all(not sympy.isprime(d + 1) for d in ds_astra),
        },
        "astra_mlfermat_n": {
            "n": 17179869180, "fac": fmt_fac(17179869180),
            "phi": int(sympy.totient(17179869180)),
            "log2_phi": int(sympy.totient(17179869180)).bit_length() - 1,
            "F5_fac": fmt_fac(2**32 + 1),
        },
    }

    out = {
        "elapsed_seconds": round(time.perf_counter() - t0, 2),
        "table_qa_small": table_qa,
        "a2_scan_10k": {
            "primes_tested": len(primes_10k),
            "failures_short_regime": a2_failures,
            "hardest_by_k": [{"k": x[0], "k_over_q": round(x[1], 4), "q": x[2], "p": x[3], "B": x[4]} for x in hardest_a2_by_k],
            "hardest_by_ratio": [{"k": x[0], "k_over_q": round(x[1], 4), "q": x[2], "p": x[3], "B": x[4]} for x in hardest_a2_by_ratio],
        },
        "a2_counts_200": a2_counts,
        "a3_scan_5k": {
            "primes_tested": len(primes_5k),
            "failures_short_regime": a3_failures,
            "hardest_by_k": [{"k": x[0], "k_over_q": round(x[1], 4), "q": x[2], "p": x[3], "B": x[4]} for x in hardest_a3_by_k],
        },
        "product_regime_a2": product_examples,
        "lem38_intervals": lem38_examples,
        "fail006_constructions": fail006_examples,
        "milestone_verifications": verifications,
    }

    out_path = OUT_DIR / "datos_hyp005.json"
    out_path.write_text(json.dumps(out, indent=2, default=int), encoding="utf-8")
    print(f"Saved {out_path} in {out['elapsed_seconds']}s")
    print(json.dumps({
        "a2_10k": out["a2_scan_10k"]["primes_tested"],
        "a2_failures": a2_failures,
        "a2_hardest_k": out["a2_scan_10k"]["hardest_by_k"][:5],
        "a3_5k": out["a3_scan_5k"]["primes_tested"],
        "a3_failures": a3_failures,
        "a3_hardest_k": out["a3_scan_5k"]["hardest_by_k"][:5],
        "fail006": [(x["K"], x["smallest_q"]) for x in fail006_examples],
        "verifications": verifications,
    }, indent=2, default=int))


if __name__ == "__main__":
    main()
