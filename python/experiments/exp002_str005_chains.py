"""EXP-002: Exact numerical test of Hito 5 (LEM-017..020, HYP-004, STR-005 prime chains)."""
from __future__ import annotations

import math
import sympy
from carmichaellab import is_probable_prime


def smallest_prime_factor_sieve(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    for i in range(2, int(limit**0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def compute_E_Q(Q: int, X_max: int, spf: list[int]) -> tuple[list[int], list[int], list[int]]:
    """
    Compute exact E_Q(k) for 1 <= k <= X_max using LEM-017:
      Rule 1: some prime power r^e >= Q (e >= 2) divides k.
      Rule 2: some prime t | k satisfies E_Q(t - 1).
    Returns (E_flag, rule1_only_count_prefix, B_Q_prefix).
    """
    E = [0] * (X_max + 1)
    r1_pref = [0] * (X_max + 1)
    B_pref = [0] * (X_max + 1)

    for k in range(2, X_max + 1):
        temp = k
        rule1 = False
        rule2 = False
        while temp > 1:
            p = spf[temp]
            pe = 1
            e = 0
            while temp % p == 0:
                temp //= p
                pe *= p
                e += 1
            if e >= 2 and pe >= Q:
                rule1 = True
                break
            if E[p - 1]:
                rule2 = True
        if rule1 or rule2:
            E[k] = 1
        r1_pref[k] = r1_pref[k - 1] + (1 if rule1 else 0)
        B_pref[k] = B_pref[k - 1] + E[k]
    return E, r1_pref, B_pref


def test_pairs_hyp004() -> None:
    print("=== 1. Testing HYP-004: finding X where N_q(X) > B_Q(X) + floor(X/q^(a-1)) + a - 2 ===")
    pairs = [
        (3, 2), (3, 3), (3, 4), (3, 5),
        (5, 2), (5, 3), (5, 4),
        (7, 2), (7, 3),
        (11, 2), (13, 2), (17, 2), (19, 2), (23, 2), (29, 2), (31, 2),
        (53, 2), (101, 2),
    ]
    X_max = 10_000
    spf = smallest_prime_factor_sieve(X_max)

    print(f"{'q':>4} {'a':>2} {'Q=q^a':>7} | {'first X':>7} | {'N_q(X)':>6} | {'RHS(X)':>6} | {'At X=5000: N_q':>14} | {'B_Q':>6} | {'X/q^(a-1)':>9} | {'margin@5000':>11}")
    print("-" * 102)
    for q, a in pairs:
        Q = q**a
        q_am1 = q ** (a - 1)
        _, _, B_pref = compute_E_Q(Q, X_max, spf)
        N_q = 0
        first_X = None
        first_stats = (0, 0)
        at5000 = (0, 0, 0)
        for X in range(1, X_max + 1):
            if is_probable_prime(1 + q * X):
                N_q += 1
            rhs = B_pref[X] + (X // q_am1) + (a - 2)
            if first_X is None and N_q > rhs:
                first_X = X
                first_stats = (N_q, rhs)
            if X == 5000:
                at5000 = (N_q, B_pref[X], X // q_am1, N_q - rhs)
        fx_str = str(first_X) if first_X is not None else "NONE"
        print(
            f"{q:4d} {a:2d} {Q:7d} | {fx_str:>7} | {first_stats[0]:6d} | {first_stats[1]:6d} | "
            f"{at5000[0]:14d} | {at5000[1]:6d} | {at5000[2]:9d} | {at5000[3]:+11d}"
        )


def analyze_chain_density() -> None:
    print("\n=== 2. Obstruction density B_Q(X)/X vs STR-005 bound Q^(-1/2) at X = 20,000 ===")
    X = 20_000
    spf = smallest_prime_factor_sieve(X)
    print(f"{'Q':>6} | {'B_Q(X)':>7} | {'Rule1 (direct r^e>=Q)':>21} | {'Rule2-only (chains)':>19} | {'B_Q/X':>8} | {'Q^(-1/2)':>8} | {'Ratio':>6}")
    print("-" * 92)
    for Q in (9, 25, 27, 49, 81, 121, 169, 289, 529, 1000, 2500):
        _, r1_pref, B_pref = compute_E_Q(Q, X, spf)
        bq = B_pref[X]
        r1 = r1_pref[X]
        r2 = bq - r1
        dens = bq / X
        q_inv_half = Q ** (-0.5)
        print(f"{Q:6d} | {bq:7d} | {r1:21d} | {r2:19d} | {dens:8.5f} | {q_inv_half:8.5f} | {dens/q_inv_half:6.2f}")


def trace_example_chains() -> None:
    print("\n=== 3. Concrete examples of Rule 2 prime chains for Q = 9 (first 10 chain-only k) ===")
    spf = smallest_prime_factor_sieve(500)
    E, r1_pref, _ = compute_E_Q(9, 500, spf)
    shown = 0
    for k in range(2, 501):
        is_r1 = (r1_pref[k] - r1_pref[k - 1]) == 1
        if E[k] and not is_r1:
            # Find which prime t | k triggered E[t-1]
            temp = k
            triggers = []
            while temp > 1:
                p = spf[temp]
                while temp % p == 0:
                    temp //= p
                if E[p - 1]:
                    triggers.append(p)
            print(f"  k={k:3d} (factors={dict(sympy.factorint(k))}): triggered by prime(s) {triggers} since t-1 in E_9")
            shown += 1
            if shown >= 10:
                break


if __name__ == "__main__":
    test_pairs_hyp004()
    analyze_chain_density()
    trace_example_chains()
