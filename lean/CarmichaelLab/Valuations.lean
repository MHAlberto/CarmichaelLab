import Mathlib.Data.Nat.Factorization.Basic

namespace CarmichaelLab

/-- The `p`-adic valuation of `n` via `Nat.factorization`. -/
abbrev pVal (p n : ℕ) : ℕ := n.factorization p

theorem pVal_mul {p a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    pVal p (a * b) = pVal p a + pVal p b := by
  simp [pVal, Nat.factorization_mul ha hb]

theorem pVal_prime_pow {p k : ℕ} (hp : p.Prime) :
    pVal p (p ^ k) = k := by
  simp [pVal, hp.factorization_pow]

end CarmichaelLab
