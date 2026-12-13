"""Symbolic factorized representation of positive integers without expanding huge products."""
from __future__ import annotations

from dataclasses import dataclass
from math import log10
from .arithmetic import is_probable_prime, prime_factorization


@dataclass(frozen=True)
class FactoredInt:
    """Exact prime-power representation prod_{p} p^{e_p} for positive integers."""

    factors: tuple[tuple[int, int], ...]

    @classmethod
    def from_dict(cls, d: dict[int, int], verify_primes: bool = True) -> "FactoredInt":
        cleaned: list[tuple[int, int]] = []
        for p, e in sorted(d.items()):
            if e < 0:
                raise ValueError(f"Negative exponent {e} for prime {p}")
            if e == 0:
                continue
            if verify_primes and not is_probable_prime(p):
                raise ValueError(f"Factor {p} is not prime")
            cleaned.append((int(p), int(e)))
        return cls(tuple(cleaned))

    @classmethod
    def from_int(cls, n: int) -> "FactoredInt":
        return cls.from_dict(prime_factorization(n), verify_primes=False)

    def as_dict(self) -> dict[int, int]:
        return dict(self.factors)

    def valuation(self, p: int) -> int:
        for q, e in self.factors:
            if q == p:
                return e
        return 0

    def primes(self) -> list[int]:
        return [p for p, _ in self.factors]

    def omega(self) -> int:
        return len(self.factors)

    def big_omega(self) -> int:
        return sum(e for _, e in self.factors)

    def log10_approx(self) -> float:
        """Approximate log10(n) for display/size estimates ONLY (never for exact equality)."""
        return sum(e * log10(p) for p, e in self.factors)

    def to_int(self, max_log10: float = 5000.0) -> int:
        """Expand to Python int with safety guard against accidental huge expansion."""
        if self.log10_approx() > max_log10:
            raise OverflowError(
                f"Refusing to expand integer with ~10^{self.log10_approx():.1f} digits "
                f"(exceeds max_log10={max_log10})."
            )
        val = 1
        for p, e in self.factors:
            val *= p**e
        return val

    def __mul__(self, other: "FactoredInt") -> "FactoredInt":
        acc = self.as_dict()
        for p, e in other.factors:
            acc[p] = acc.get(p, 0) + e
        return FactoredInt.from_dict(acc, verify_primes=False)

    def divides(self, other: "FactoredInt") -> bool:
        other_d = other.as_dict()
        return all(other_d.get(p, 0) >= e for p, e in self.factors)

    def exact_div(self, divisor: "FactoredInt") -> "FactoredInt":
        if not divisor.divides(self):
            raise ValueError("divisor does not divide self")
        acc = self.as_dict()
        for p, e in divisor.factors:
            rem = acc[p] - e
            if rem == 0:
                del acc[p]
            else:
                acc[p] = rem
        return FactoredInt.from_dict(acc, verify_primes=False)

    def totient_factored(self) -> "FactoredInt":
        """Compute exact prime factorization of phi(self) without expanding self."""
        acc: dict[int, int] = {}
        for p, e in self.factors:
            if e > 1:
                acc[p] = acc.get(p, 0) + (e - 1)
            for q, qe in prime_factorization(p - 1).items():
                acc[q] = acc.get(q, 0) + qe
        return FactoredInt.from_dict(acc, verify_primes=False)

    def same_totient(self, other: "FactoredInt") -> bool:
        """Exact symbolic comparison: phi(self) == phi(other) without expanding integers."""
        return self.totient_factored() == other.totient_factored()

    def radical(self) -> "FactoredInt":
        return FactoredInt(tuple((p, 1) for p, _ in self.factors))

    def format_symbolic(self) -> str:
        if not self.factors:
            return "1"
        return " * ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in self.factors)
