"""EXP-005: Algorithmic magnitude analysis of explicit constants C(B) and R(B) in LEM-029 / STR-007."""
from __future__ import annotations

import math


def analyze_explicit_constants() -> None:
    print("=== Algorithmic Magnitude of Explicit Constants C(B) and R(B) (LEM-029 / STR-007) ===")
    print("Formulas: D = 12*B, y = (4*D^2)^D, C(B) = 6*(1 + 4*D*y^y*(1+D)^2) + 3, R(B) = max(y, (2*C(B))^12, 2^(2*(10^12+B+1)))")
    print(f"{'B':>6} | {'D=12B':>7} | {'log10(y)':>12} | {'log10(log10(C(B)))':>18} | {'log10(log10(R(B)))':>18}")
    print("-" * 74)
    for B in (1, 3, 10, 100, 1000, 30000):
        D = 12 * B
        log10_y = D * math.log10(4 * D * D)
        # C(B) ~ 24 * D * (1+D)^2 * y^y => log10(C(B)) ~ y * log10(y)
        # So log10(log10(C(B))) ~ log10(y) + log10(log10(y))
        log10_log10_C = log10_y + math.log10(log10_y)
        # R(B) = max(y, (2*C(B))^12, 2^(2*(10^12+B+1)))
        # log10((2*C(B))^12) ~ 12 * log10(C(B)) => log10(log10(R(B))) ~ log10(12) + log10_log10_C
        log10_log10_R = math.log10(12) + log10_log10_C
        print(f"{B:6d} | {D:7d} | {log10_y:12.2f} | {log10_log10_C:18.2f} | {log10_log10_R:18.2f}")


if __name__ == "__main__":
    analyze_explicit_constants()
