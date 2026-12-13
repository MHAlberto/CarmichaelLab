"""Automated tests for exact arithmetic and FactoredInt cross-checked with SymPy."""
from __future__ import annotations

from hypothesis import given, strategies as st
import pytest
import sympy

from carmichaellab import (
    FactoredInt,
    divisors,
    euler_totient,
    is_prime_deterministic_u64,
    mod_inv,
    mod_pow,
    multiplicative_eval,
    p_adic_valuation,
    prime_factorization,
    radical,
    totient_preimages,
    unitary_divisors,
)


@given(st.integers(min_value=1, max_value=50_000))
def test_totient_matches_sympy(n: int) -> None:
    assert euler_totient(n) == int(sympy.totient(n))


@given(st.integers(min_value=1, max_value=20_000))
def test_factored_totient_matches_exact(n: int) -> None:
    fn = FactoredInt.from_int(n)
    assert fn.totient_factored().to_int() == euler_totient(n)


@given(st.integers(min_value=1, max_value=10_000))
def test_divisors_and_radical(n: int) -> None:
    assert divisors(n) == sympy.divisors(n)
    rad = radical(n)
    assert all(n % p == 0 for p in prime_factorization(rad))
    for d in unitary_divisors(n):
        assert sympy.gcd(d, n // d) == 1


@given(st.integers(min_value=0, max_value=100_000))
def test_deterministic_primality_u64(n: int) -> None:
    assert is_prime_deterministic_u64(n) == sympy.isprime(n)


def test_carmichael_small_totient_preimages() -> None:
    # Known values of A(k) for small even k: never 1
    assert totient_preimages(1) == [1, 2]
    assert totient_preimages(2) == [3, 4, 6]
    assert totient_preimages(4) == [5, 8, 10, 12]
    assert totient_preimages(6) == [7, 9, 14, 18]
    assert totient_preimages(14) == []  # non-totient
    for k in range(1, 200):
        pre = totient_preimages(k)
        assert len(pre) != 1
        assert all(euler_totient(m) == k for m in pre)


def test_huge_factored_int_without_expansion() -> None:
    # 2^100000 * 3^50000 vs 2^100000 * 3^50000: symbolic totient works without expanding
    a = FactoredInt.from_dict({2: 100_000, 3: 50_000})
    b = FactoredInt.from_dict({2: 100_001, 3: 50_000})
    phi_a = a.totient_factored()
    assert phi_a.valuation(2) == 100_000  # 2^99999 * (3-1) = 2^100000
    assert phi_a.valuation(3) == 49_999
    assert not a.same_totient(b)
    with pytest.raises(OverflowError):
        a.to_int(max_log10=1000.0)


def test_p_adic_and_modular_arithmetic() -> None:
    assert p_adic_valuation(360, 2) == 3
    assert p_adic_valuation(360, 3) == 2
    assert p_adic_valuation(360, 5) == 1
    assert p_adic_valuation(360, 7) == 0
    assert mod_pow(3, 100, 101) == 1
    assert (7 * mod_inv(7, 101)) % 101 == 1
    assert multiplicative_eval(360, lambda p, e: (p - 1) * (p ** (e - 1))) == euler_totient(360)
