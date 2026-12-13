import CarmichaelLab.SiftedMass
import Mathlib.Tactic.Positivity

namespace CarmichaelLab

open Finset

/-- Finite part of LEM-022. The tail interval is disjoint from the small
cofactors. No statement about zeros of L-functions is assumed by Lean. -/
theorem small_prime_weight_of_tail {z y : ℕ} {P : Finset ℕ} (w : ℕ → ℝ)
    (hw : ∀ n, 0 ≤ w n) (hp : ∀ p ∈ P, Nat.Prime p ∧ z < p ∧ p ≤ y)
    (hm : ∀ p ∈ P, ∀ m ∈ Icc 1 z, w (p * m) = w p * w m)
    (hpos : 0 < ∑ m ∈ Icc 1 z, w m)
    (htail : (∑ n ∈ Ioc z (y * z), w n) ≤ (∑ m ∈ Icc 1 z, w m) / 16) :
    ∑ p ∈ P, w p ≤ (1 : ℝ) / 16 := by
  apply le_of_mul_le_mul_right _ hpos
  exact (large_prime_mass w hw hp hm).trans (by linarith only [htail])

/-- The terms e(p) also cover inert prime squares. -/
theorem divisor_mass_bound {S P : Finset ℕ} {M : ℝ} (hM : 0 ≤ M)
    (f w e : ℕ → ℝ)
    (hp : ∑ p ∈ P, w p ≤ (1 : ℝ) / 16)
    (hloc : ∀ p ∈ P, (∑ n ∈ S, if p ∣ n then f n else 0) ≤ 2 * M * w p + e p)
    (he : f 1 + ∑ p ∈ P, e p ≤ M / 8) :
    f 1 + divisorMass S P f ≤ M / 4 := by
  have h := sum_le_sum hloc
  rw [sum_add_distrib, ← mul_sum] at h
  have h' := mul_le_mul_of_nonneg_left hp (show 0 ≤ 2 * M by linarith only [hM])
  unfold divisorMass
  linarith only [h, h', he]

/-- Finite certificate for the exceptional branch. The estimates on the
sifted mass, harmonic tail and individual divisors are explicit hypotheses. -/
theorem exceptional_chain_test {S : Finset ℕ} {q X z y a : ℕ} {M : ℝ}
    (hs : SiftedClass S q X z) (hq : 0 < q)
    (hy : ∀ p ∈ middlePrimes (q * X + 1) z, p ≤ y)
    (f w e : ℕ → ℝ)
    (hf : ∀ n, 0 ≤ f n) (hp : ∀ p ∈ S, Nat.Prime p → f p ≤ 2)
    (hw : ∀ n, 0 ≤ w n)
    (hm : ∀ p ∈ middlePrimes (q * X + 1) z,
      ∀ m ∈ Icc 1 z, w (p * m) = w p * w m)
    (hpos : 0 < ∑ m ∈ Icc 1 z, w m)
    (htail : (∑ n ∈ Ioc z (y * z), w n) ≤ (∑ m ∈ Icc 1 z, w m) / 16)
    (hmain : M / 2 ≤ ∑ n ∈ S, f n)
    (hloc : ∀ p ∈ middlePrimes (q * X + 1) z,
      (∑ n ∈ S, if p ∣ n then f n else 0) ≤ 2 * M * w p + e p)
    (he : f 1 + ∑ p ∈ middlePrimes (q * X + 1) z, e p ≤ M / 8)
    (hthreshold :
      8 * ((obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) : ℕ) : ℝ) < M) :
    obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) < progressionCount q X := by
  have hM : 0 ≤ M := le_trans (by positivity) hthreshold.le
  have hbound := small_prime_weight_of_tail w hw (P := middlePrimes (q * X + 1) z)
    (fun p h => ⟨(mem_filter.mp h).2.1, (mem_filter.mp h).2.2.1, hy p h⟩)
    hm hpos htail
  exact chain_test_of_sifted_mass hs hq f hf hp M hmain
    (divisor_mass_bound hM f w e hbound hloc he) a hthreshold

/-- The two remaining obligations are separate. A cutoff by itself is insufficient. -/
def WinsAt (q a X : ℕ) : Prop :=
  obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) < progressionCount q X

theorem no_pom_of_two_scales_and_small_cases (cutoff B₀ B₁ : ℕ)
    (hlarge : ∀ q a : ℕ, q.Prime → q ≠ 2 → 2 ≤ a → cutoff ≤ q ^ a →
      WinsAt q a ((q ^ a) ^ B₀) ∨ WinsAt q a ((q ^ a) ^ B₁))
    (hsmall : ∀ q a : ℕ, q.Prime → q ≠ 2 → 2 ≤ a → q ^ a < cutoff →
      ∃ X, WinsAt q a X) : ¬ ∃ n, SatisfiesPomeranceCondition n := by
  apply no_pom_of_chain_supply
  intro q a hq ho ha
  rcases lt_or_ge (q ^ a) cutoff with h | h
  · exact hsmall q a hq ho ha h
  rcases hlarge q a hq ho ha h with h₀ | h₁
  · exact ⟨_, h₀⟩
  · exact ⟨_, h₁⟩

end CarmichaelLab
