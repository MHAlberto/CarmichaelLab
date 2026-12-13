import CarmichaelLab.FirstGap
import Mathlib.NumberTheory.Bertrand

namespace CarmichaelLab

/-- One factor 2 comes from the repeated prime 2. Each later interval
(2^j, 2^(j+1)] contributes a distinct odd prime by Bertrand's postulate. -/
theorem dyadic_product (a : ℕ) :
    2 ^ a ∣ 2 * predProduct (primesBelow (2 ^ a + 1)) := by
  induction a with
  | zero => simp
  | succ a ih =>
    by_cases hz : a = 0
    · subst a
      rw [pow_one]
      exact Nat.dvd_mul_right _ _
    obtain ⟨p, hp, hl, hu⟩ := Nat.exists_prime_lt_and_le_two_mul (2 ^ a) (by positivity)
    have h2 : 2 ≤ 2 ^ a := by
      simpa using Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ a by omega)
    have hd := even_iff_two_dvd.mp (hp.even_sub_one (by omega))
    have hx : p ∉ primesBelow (2 ^ a + 1) := by
      intro h
      have := Finset.mem_range.mp (Finset.mem_filter.mp h).1
      omega
    have hs : insert p (primesBelow (2 ^ a + 1)) ⊆ primesBelow (2 ^ (a + 1) + 1) := by
      rw [pow_succ']
      intro q hq
      rcases Finset.mem_insert.mp hq with rfl | h
      · exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hp⟩
      · obtain ⟨hr, hpr⟩ := Finset.mem_filter.mp h
        have := Finset.mem_range.mp hr
        exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hpr⟩
    have hprod := Finset.prod_dvd_prod_of_subset _ _ (fun x : ℕ => x - 1) hs
    rw [Finset.prod_insert hx, pow_succ'] at hprod
    rw [pow_succ']
    refine (mul_dvd_mul hd ih).trans ?_
    rw [mul_left_comm (p - 1) 2]
    exact mul_dvd_mul_left 2 hprod

end CarmichaelLab
