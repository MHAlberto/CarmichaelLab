"""EXP-001: Numerical exploration of HYP-001, HYP-002, and HYP-003 (LEM-010, LEM-014, LEM-016)."""
from __future__ import annotations

import sympy
from carmichaellab import is_probable_prime, prime_factorization


def in_C_Q(k: int, Q: int) -> bool:
    """Return True iff every prime power p^e || k satisfies p^e < Q."""
    for p, e in prime_factorization(k).items():
        if p**e >= Q:
            return False
    return True


def explore_a2(q_limit: int = 1000) -> None:
    print(f"=== 1. HYP-002 / HYP-003 (a = 2): odd primes q <= {q_limit} ===")
    print("Goal: find at least 1 prime p = 1 + q*k with q nmid k and k < q^2 (HYP-002) or k in C_{q^2} (HYP-003).")
    worst_ratio = (0.0, 0, 0, 0)
    worst_k = (0, 0, 0)
    sample_rows = []
    failures = []

    for q in sympy.primerange(3, q_limit + 1):
        Q = q * q
        found_k = None
        # Only even k can make 1 + q*k odd (for odd q)
        for k in range(2, Q, 2):
            if k % q == 0:
                continue
            if is_probable_prime(1 + q * k):
                found_k = k
                break
        if found_k is None:
            failures.append(q)
            continue
        p = 1 + q * found_k
        ratio_q = found_k / q
        if q <= 31:
            sample_rows.append((q, Q, found_k, p, ratio_q))
        if ratio_q > worst_ratio[0]:
            worst_ratio = (ratio_q, q, found_k, p)
        if found_k > worst_k[0]:
            worst_k = (found_k, q, p)

    print("\nSmall odd primes (q <= 31):")
    print(f"{'q':>4} | {'Q=q^2':>6} | {'min k':>6} | {'p=1+qk':>8} | {'k/q':>6} | {'k/q^2':>8}")
    print("-" * 52)
    for q, Q, k, p, rq in sample_rows:
        print(f"{q:4d} | {Q:6d} | {k:6d} | {p:8d} | {rq:6.2f} | {k/Q:8.5f}")

    print(f"\nChecked {len(list(sympy.primerange(3, q_limit + 1)))} odd primes q <= {q_limit}. Failures: {len(failures)}")
    print(f"Worst k/q ratio : q={worst_ratio[1]}, min k={worst_ratio[2]}, p={worst_ratio[3]} (k/q={worst_ratio[0]:.3f}, k/q^2={worst_ratio[2]/(worst_ratio[1]**2):.5f})")
    print(f"Largest min k   : q={worst_k[1]}, min k={worst_k[0]}, p={worst_k[2]} (ceiling q^2={worst_k[1]**2})")


def explore_higher_a() -> None:
    print("\n=== 2. Higher exponents a = 2..5 (HYP-002 witness count vs required a-1) ===")
    print(f"{'q':>3} | {'a':>2} | {'Q=q^a':>8} | {'needed (a-1)':>12} | {'HYP-002 witnesses (k<Q)':>23} | {'first 3 witnesses p=1+qk'}")
    print("-" * 88)
    for q in (3, 5, 7, 11, 13):
        for a in (2, 3, 4):
            Q = q**a
            witnesses = []
            for k in range(2, Q, 2):
                if k % q == 0:
                    continue
                p = 1 + q * k
                if is_probable_prime(p):
                    witnesses.append((k, p))
            first3 = ", ".join(f"{p}(k={k})" for k, p in witnesses[:3])
            print(f"{q:3d} | {a:2d} | {Q:8d} | {a-1:12d} | {len(witnesses):23d} | {first3}")


def explore_hyp003_extra_cofactors() -> None:
    print("\n=== 3. How HYP-003 extends beyond k < q^2 using k in C_{q^2} (a=2) ===")
    for q in (3, 5, 7):
        Q = q * q
        extra = []
        for k in range(Q + 1, Q * 4):
            if k % 2 != 0 or k % q == 0:
                continue
            if in_C_Q(k, Q) and is_probable_prime(1 + q * k):
                extra.append((k, 1 + q * k, prime_factorization(k)))
            if len(extra) >= 3:
                break
        summary = "; ".join(f"k={k} {fac} -> p={p}" for k, p, fac in extra)
        print(f"  q={q} (Q={Q}): {summary}")


def explore_hyp001(r_limit: int = 50_000) -> None:
    print(f"\n=== 4. HYP-001 check: r-1 | phi(P_<r^2) for all primes r <= {r_limit} ===")
    # Maintain cumulative v_q(phi(P_<r^2)) = 1 (from P_<r) + sum_{l < r} v_q(l-1)
    # Wait: v_q(P_<r) = 1 iff q < r. So v_q(phi(P_<r^2)) = 1 + sum_{l < r} v_q(l-1).
    cum_val: dict[int, int] = {}
    failures = []
    tightest = []  # (margin, r, q, e)

    for r in sympy.primerange(2, r_limit + 1):
        fac = prime_factorization(r - 1) if r > 2 else {}
        min_margin = 10**9
        min_pair = None
        for q, e in fac.items():
            avail = 1 + cum_val.get(q, 0)  # q < r always holds since q | (r-1)
            margin = avail - e
            if margin < min_margin:
                min_margin = margin
                min_pair = (q, e, avail)
            if margin < 0:
                failures.append((r, q, e, avail))
        if min_pair is not None and min_margin <= 1:
            tightest.append((min_margin, r, min_pair[0], min_pair[1], min_pair[2]))
        # Update cumulative valuations with (r - 1)
        for q, e in fac.items():
            cum_val[q] = cum_val.get(q, 0) + e

    print(f"Primes tested: {sympy.primepi(r_limit)} | Failures of HYP-001: {len(failures)}")
    if failures:
        print("FIRST FAILURES:", failures[:10])
    print(f"Tight cases (margin <= 1, i.e., avail - e <= 1): {len(tightest)} found. Examples:")
    for m, r, q, e, avail in tightest[:10]:
        print(f"  r={r:6d} (r-1 has {q}^{e}, available={avail}, margin={m})")


if __name__ == "__main__":
    explore_a2(1000)
    explore_higher_a()
    explore_hyp003_extra_cofactors()
    explore_hyp001(50_000)
