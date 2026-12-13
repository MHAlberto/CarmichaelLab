import Mathlib.Data.Nat.Factorization.Basic

namespace CarmichaelLab

/-- Radical of a natural number: product of its distinct prime factors. -/
def radical (n : ℕ) : ℕ :=
  ∏ p ∈ n.primeFactors, p

theorem radical_pos (n : ℕ) : 0 < radical n := by
  unfold radical
  apply Nat.pos_of_ne_zero
  rw [Finset.prod_ne_zero_iff]
  intro p hp
  exact (Nat.prime_of_mem_primeFactors hp).ne_zero

theorem prime_dvd_of_mem_primeFactors {n p : ℕ} (hp : p ∈ n.primeFactors) :
    p.Prime ∧ p ∣ n :=
  ⟨Nat.prime_of_mem_primeFactors hp, Nat.dvd_of_mem_primeFactors hp⟩

end CarmichaelLab
