import Mathlib.Data.Nat.Totient

namespace CarmichaelLab

/-- If `n` is odd and positive, then `φ(2 * n) = φ(n)`. -/
theorem totient_two_mul_of_odd {n : ℕ} (hodd : Odd n) :
    Nat.totient (2 * n) = Nat.totient n := by
  have hcop : Nat.Coprime 2 n := by
    rw [Nat.coprime_two_left]
    exact hodd
  rw [Nat.totient_mul hcop, Nat.totient_two, one_mul]

/-- If `2 ∣ n`, then `φ(2 * n) = 2 * φ(n)`. -/
theorem totient_two_mul_of_even {n : ℕ} (heven : 2 ∣ n) :
    Nat.totient (2 * n) = 2 * Nat.totient n := by
  exact Nat.totient_mul_of_dvd heven

/-- Multiplicativity wrapper for `Nat.totient`. -/
theorem totient_mul_coprime {a b : ℕ} (h : Nat.Coprime a b) :
    Nat.totient (a * b) = Nat.totient a * Nat.totient b :=
  Nat.totient_mul h

/-- Prime power totient wrapper. -/
theorem totient_prime_power {p k : ℕ} (hp : p.Prime) (hk : 0 < k) :
    Nat.totient (p ^ k) = p ^ (k - 1) * (p - 1) :=
  Nat.totient_prime_pow hp hk

end CarmichaelLab
