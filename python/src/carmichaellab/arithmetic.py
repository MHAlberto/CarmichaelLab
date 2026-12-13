"""Exact integer arithmetic and number-theoretic functions (no floating-point approximations)."""
from __future__ import annotations

from collections.abc import Callable
from math import gcd
import gmpy2
import sympy


def _require_pos_int(n: int, name: str = "n") -> int:
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError(f"{name} must be a positive integer, got {n!r}")
    return n


def prime_factorization(n: int) -> dict[int, int]:
    """Return exact prime factorization {p: e} of positive integer n."""
    n = _require_pos_int(n)
    if n == 1:
        return {}
    return {int(p): int(e) for p, e in sorted(sympy.factorint(n).items())}


def euler_totient(n: int) -> int:
    """Compute exact Euler totient phi(n) via prime factorization."""
    n = _require_pos_int(n)
    result = 1
    for p, e in prime_factorization(n).items():
        result *= (p - 1) * (p ** (e - 1))
    return result


def p_adic_valuation(n: int, p: int) -> int:
    """Return exact p-adic valuation v_p(n) for prime p and positive integer n."""
    n = _require_pos_int(n)
    p = _require_pos_int(p, "p")
    if not is_probable_prime(p):
        raise ValueError(f"p must be prime, got {p}")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def radical(n: int) -> int:
    """Return rad(n) = product of distinct prime factors of n."""
    n = _require_pos_int(n)
    r = 1
    for p in prime_factorization(n):
        r *= p
    return r


def divisors(n: int) -> list[int]:
    """Return sorted list of all positive divisors of n."""
    n = _require_pos_int(n)
    divs = [1]
    for p, e in prime_factorization(n).items():
        new_divs = []
        pe = 1
        for _ in range(e + 1):
            for d in divs:
                new_divs.append(d * pe)
            pe *= p
        divs = new_divs
    divs.sort()
    return divs


def unitary_divisors(n: int) -> list[int]:
    """Return sorted list of unitary divisors d | n (i.e. gcd(d, n/d) = 1)."""
    n = _require_pos_int(n)
    divs = [1]
    for p, e in prime_factorization(n).items():
        pe = p**e
        divs = divs + [d * pe for d in divs]
    divs.sort()
    return divs


def is_prime_deterministic_u64(n: int) -> bool:
    """Deterministic primality test for 0 <= n < 2^64 using known Miller-Rabin bases."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError("n must be an integer")
    if n < 0 or n >= (1 << 64):
        raise ValueError("is_prime_deterministic_u64 requires 0 <= n < 2^64")
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for sp in small_primes:
        if n == sp:
            return True
        if n % sp == 0:
            return False
    # Deterministic bases valid for all n < 2^64 (Sorenson & Webster 2015 / Sinclair 2011)
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def is_probable_prime(n: int) -> bool:
    """Probabilistic Baillie-PSW primality test via GMP (exact for all n < 2^64)."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        return False
    return bool(gmpy2.is_prime(n))


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Exact modular exponentiation base^exp mod mod."""
    if mod <= 0:
        raise ValueError("mod must be positive")
    if exp < 0:
        base = mod_inv(base, mod)
        exp = -exp
    return pow(base, exp, mod)


def mod_inv(a: int, mod: int) -> int:
    """Exact modular inverse a^{-1} mod mod."""
    if mod <= 0:
        raise ValueError("mod must be positive")
    if gcd(a, mod) != 1:
        raise ValueError(f"{a} is not invertible modulo {mod}")
    return pow(a, -1, mod)


def multiplicative_eval(n: int, prime_power_fn: Callable[[int, int], int]) -> int:
    """Evaluate a multiplicative arithmetic function f(n) = prod_{p^e || n} f(p^e)."""
    n = _require_pos_int(n)
    acc = 1
    for p, e in prime_factorization(n).items():
        acc *= prime_power_fn(p, e)
    return acc


def totient_preimages(k: int) -> list[int]:
    """Return sorted list of all positive integers n with phi(n) = k (exact backtracking)."""
    k = _require_pos_int(k, "k")
    if k == 1:
        return [1, 2]
    if k % 2 == 1:
        return []
    # Candidate primes p with (p - 1) | k
    divs = divisors(k)
    cand_primes = sorted(d + 1 for d in divs if is_probable_prime(d + 1))

    solutions: list[int] = []

    def backtrack(idx: int, rem: int, current_n: int) -> None:
        if rem == 1:
            solutions.append(current_n)
            return
        for i in range(idx, len(cand_primes)):
            p = cand_primes[i]
            if p - 1 > rem:
                break
            if rem % (p - 1) == 0:
                r = rem // (p - 1)
                n_val = current_n * p
                backtrack(i + 1, r, n_val)
                while r % p == 0:
                    r //= p
                    n_val *= p
                    backtrack(i + 1, r, n_val)

    backtrack(0, k, 1)
    solutions.sort()
    return solutions
