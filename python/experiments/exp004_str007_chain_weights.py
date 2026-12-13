"""EXP-004: Numerical verification of Session 5 (LEM-028 column contraction & LEM-029 telescoping)."""
from __future__ import annotations

import math
import sympy
from carmichaellab import is_probable_prime


def build_chain_set(Y: int, p: int) -> list[int]:
    """Build exact T(Y, p): primes t <= Y reachable from prime p via p_i | (p_{i+1} - 1)."""
    if p > Y or not is_probable_prime(p):
        return []
    visited = {p}
    frontier = [p]
    while frontier:
        nxt = []
        for u in frontier:
            # t = m*u + 1 <= Y
            max_m = (Y - 1) // u
            for m in range(2, max_m + 1, 2):
                t = m * u + 1
                if t not in visited and is_probable_prime(t):
                    visited.add(t)
                    nxt.append(t)
        frontier = nxt
    return sorted(visited)


def test_lem028_columns_and_chains() -> None:
    print("=== 1. LEM-028 Column Contraction & Exact Chain Bound #T(Y, p) <= 4*D*W*(Y/p)^s ===")
    # Test D = 1 (s = 2, y = 4, W = 2*3 = 6, A = {1, 5}, contraction bound 1 - 1/4 = 0.75)
    D = 1
    s = 1.0 + 1.0 / D  # 2.0
    y = (4 * D * D) ** D  # 4
    W = 1
    for r in sympy.primerange(2, y + 1):
        W *= r
    A = [a for a in range(1, W + 1) if math.gcd(a, W) == 1]
    Y_col = 2000
    print(f"Parameters: D={D}, s={s}, y={y}, W={W}, |A|={len(A)}, target column sum <= {1 - 1/(4*D):.4f}")
    for b in A:
        col_sum = 0.0
        for a in A:
            for m in range(1, Y_col + 1):
                if (m * a + 1) % W == b % W:
                    col_sum += m ** (-s)
        print(f"  Class b={b} mod {W}: sum_a M_{{a,{b}}} (up to m={Y_col}) = {col_sum:.6f} <= {1 - 1/(4*D):.4f} (ok={col_sum <= 1 - 1/(4*D)})")

    print(f"\nExact chain counts #T(Y, p) vs LEM-028 bound 4*D*W*(Y/p)^s (D={D}, W={W}, 4DW={4*D*W}):")
    print(f"{'p':>5} | {'Y':>7} | {'#T(Y,p)':>8} | {'4DW*(Y/p)^s':>14} | {'ratio':>10} | {'valid':>5}")
    print("-" * 64)
    for p in (5, 7, 11, 13, 19, 31, 101):
        for Y in (500, 5000):
            T = build_chain_set(Y, p)
            bound = 4 * D * W * ((Y / p) ** s)
            print(f"{p:5d} | {Y:7d} | {len(T):8d} | {bound:14.2f} | {len(T)/bound:10.6f} | {str(len(T) <= bound):>5}")


def test_lem029_discrete_telescoping() -> None:
    print("\n=== 2. LEM-029 Discrete Telescoping Check: sum_{j=1}^Y j^(-1-1/D) + D*Y^(-1/D) <= 1 + D ===")
    print(f"{'D':>4} | {'Y':>6} | {'LHS':>12} | {'RHS (1+D)':>10} | {'margin':>10} | {'valid':>5}")
    print("-" * 60)
    all_ok = True
    for D in (1, 2, 4, 12, 36):
        s = 1.0 + 1.0 / D
        for Y in (1, 10, 100, 2000):
            lhs = sum(j ** (-s) for j in range(1, Y + 1)) + D * (Y ** (-1.0 / D))
            rhs = 1.0 + D
            ok = lhs <= rhs + 1e-12
            all_ok = all_ok and ok
            if Y in (10, 2000):
                print(f"{D:4d} | {Y:6d} | {lhs:12.6f} | {rhs:10.4f} | {rhs-lhs:10.6f} | {str(ok):>5}")
    print(f"All discrete telescoping checks passed: {all_ok}")


if __name__ == "__main__":
    test_lem028_columns_and_chains()
    test_lem029_discrete_telescoping()
