"""Cross-tool bridge tests: Python <-> Rust JSON CLI <-> PARI/GP <-> SymPy."""
from __future__ import annotations

import sympy
from carmichaellab.bridges import call_pari_gp, call_rust_cli


def test_python_rust_cross_validation() -> None:
    for n in (1, 12, 360, 999_983, 123_456_789):
        resp = call_rust_cli("totient", {"n": n})
        assert resp["totient"] == int(sympy.totient(n))

    fac = call_rust_cli("factorize", {"n": 360})
    assert fac["factors"] == [[2, 3], [3, 2], [5, 1]]

    sym = call_rust_cli("factored-totient", {"factors": {"2": 100000, "3": 50000}})
    assert sym["factors"] == {"2": 100000, "3": 49999}

    pr = call_rust_cli("primality", {"n": "170141183460469231731687303715884105727"})
    assert pr["kind"] == "probable_prime"


def test_python_pari_gp_cross_validation() -> None:
    assert int(call_pari_gp("eulerphi(360)")) == int(sympy.totient(360))
    assert int(call_pari_gp("isprime(2^61 - 1)")) == 1
