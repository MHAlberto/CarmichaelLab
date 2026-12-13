"""EXP-003: Numerical verification of Session 4 (STR-006, LEM-021..027, ShortScale & weighted rho-sieve)."""
from __future__ import annotations

import math
import sympy
from carmichaellab import is_probable_prime


def test_lem027_short_certificate(Q_limit: int = 50_000) -> None:
    print(f"=== 1. LEM-027 Short Certificate Check: all odd prime powers Q = q^a <= {Q_limit} (a >= 2) ===")
    pairs = []
    for q in sympy.primerange(3, int(Q_limit**0.5) + 1):
        a = 2
        while q**a <= Q_limit:
            pairs.append((q, a, q**a))
            a += 1
    pairs.sort(key=lambda t: t[2])

    passed = 0
    failed = []
    tightest = []
    samples = []

    for q, a, Q in pairs:
        X_star = q ** (a - 1) - 1
        needed = a - 1
        count = 0
        first_primes = []
        # Even k only since q is odd
        for k in range(2, X_star + 1, 2):
            p = 1 + q * k
            if is_probable_prime(p):
                count += 1
                if len(first_primes) < 3:
                    first_primes.append(p)
        margin = count - needed
        if margin >= 0:
            passed += 1
        else:
            failed.append((q, a, Q, count, needed))
        if margin <= 2 or (q, a) in {(3, 2), (3, 3), (3, 4), (3, 9), (5, 2), (5, 6), (7, 2), (7, 5), (11, 2), (17, 2), (101, 2), (223, 2)}:
            samples.append((q, a, Q, X_star, needed, count, margin, first_primes))
        if margin <= 3:
            tightest.append((margin, q, a, Q, count, needed))

    print(f"Total pairs (q, a) with Q = q^a <= {Q_limit}: {len(pairs)}")
    print(f"Certified by LEM-027 short scale: {passed}/{len(pairs)} | Failures: {len(failed)}")
    if failed:
        print("FAILURES:", failed[:10])

    print(f"\n{'q':>4} {'a':>2} {'Q=q^a':>7} | {'X*=q^(a-1)-1':>12} | {'needed':>6} | {'N_q(X*)':>7} | {'margin':>7} | {'first witnesses'}")
    print("-" * 82)
    seen = set()
    for q, a, Q, xs, nd, cnt, mrg, fp in samples:
        if (q, a) in seen:
            continue
        seen.add((q, a))
        print(f"{q:4d} {a:2d} {Q:7d} | {xs:12d} | {nd:6d} | {cnt:7d} | {mrg:+7d} | {fp}")


def legendre(n: int, q: int) -> int:
    r = n % q
    if r == 0:
        return 0
    return 1 if pow(r, (q - 1) // 2, q) == 1 else -1


def rho_chi(n: int, q: int) -> int:
    """rho(n) = sum_{d | n} chi(d) where chi is Legendre symbol mod q."""
    if n == 1:
        return 1
    acc = 1
    for p, e in sympy.factorint(n).items():
        c = legendre(p, q)
        if c == 1:
            acc *= (e + 1)
        elif c == -1:
            acc *= (1 if e % 2 == 0 else 0)
        else:
            acc *= 1
    return acc


def test_lem023_multiplicative_identity() -> None:
    print("\n=== 2. LEM-023 Multiplicative Identity Check: rho(d*m) = sum_{h|(d,m)} mu(h)*chi(h)*rho(d/h)*rho(m/h) ===")
    checked = 0
    mismatches = 0
    for q in (5, 7, 11, 23, 163):
        for d in range(1, 60):
            if d % q == 0 or not sympy.ntheory.factor_.is_squarefree(d) if hasattr(sympy.ntheory.factor_, "is_squarefree") else False:
                continue
            # Check squarefree d coprime to q
            fac_d = sympy.factorint(d)
            if d % q == 0 or any(e > 1 for e in fac_d.values()):
                continue
            for m in range(1, 40):
                lhs = rho_chi(d * m, q)
                g = math.gcd(d, m)
                rhs = 0
                for h in sympy.divisors(g):
                    rhs += int(sympy.mobius(h)) * legendre(h, q) * rho_chi(d // h, q) * rho_chi(m // h, q)
                checked += 1
                if lhs != rhs:
                    mismatches += 1
    print(f"Verified identity on {checked} triples (q, d, m): mismatches = {mismatches}")


def test_lem025_mass_concentration() -> None:
    print("\n=== 3. LEM-025 Finite Mass Inequality & Inert-Prime Concentration (Siegel-like q = 163 vs typical q) ===")
    # For odd prime q, let S = {n <= x : n == 1 mod q, all prime factors > z}
    # Check exact LEM-025: sum_{n in S} rho(n) <= rho(1) + 2*N_q(X) + sum_{p in P} sum_{n in S, p|n} rho(n)
    print(f"{'q':>4} {'z':>3} {'X':>6} | {'sum rho(S)':>10} | {'2*N_q(X)':>8} | {'comp_mass':>9} | {'LEM-025 RHS':>11} | {'prime_share':>11} | {'valid':>5}")
    print("-" * 88)
    configs = [
        (7, 5, 2000),
        (11, 5, 2000),
        (23, 7, 2000),
        (43, 11, 2000),
        (67, 13, 2000),
        (163, 23, 2000),   # Heegner prime: chi(p) = -1 for all primes p < 41!
    ]
    for q, z, X in configs:
        x = q * X + 1
        small_primes = list(sympy.primerange(2, z + 1))
        S = []
        N_q_in_S = 0
        total_mass = 0
        prime_mass = 0
        comp_mass_exact = 0
        comp_double_sum = 0

        for k in range(0, X + 1):
            n = 1 + q * k
            if n > 1 and any(n % sp == 0 for sp in small_primes):
                continue
            r = rho_chi(n, q)
            total_mass += r
            if n == 1:
                continue
            if is_probable_prime(n):
                N_q_in_S += 1
                prime_mass += r
            else:
                comp_mass_exact += r
                # Count each prime divisor p of n with z < p <= sqrt(x)
                for p in sympy.factorint(n):
                    if z < p and p * p <= x:
                        comp_double_sum += r

        # Total N_q(X) over all 1 <= k <= X (including primes <= z, though here n = 1+qk > z usually)
        N_q_all = sum(1 for k in range(1, X + 1) if is_probable_prime(1 + q * k))
        rhs = 1 + 2 * N_q_all + comp_double_sum
        valid = total_mass <= rhs
        prime_share = prime_mass / total_mass if total_mass > 0 else 0.0
        print(
            f"{q:4d} {z:3d} {X:6d} | {total_mass:10d} | {2*N_q_all:8d} | {comp_double_sum:9d} | {rhs:11d} | {100*prime_share:10.1f}% | {str(valid):>5}"
        )


if __name__ == "__main__":
    test_lem027_short_certificate(50_000)
    test_lem023_multiplicative_identity()
    test_lem025_mass_concentration()
