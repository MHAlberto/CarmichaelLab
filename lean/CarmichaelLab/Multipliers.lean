import Mathlib.NumberTheory.PrimesCongruentOne

namespace CarmichaelLab

/-- LEM-015. Even allowing every positive exponent, a fixed finite list
of multipliers cannot guarantee a prime for all prime bases. -/
theorem no_bounded_multipliers (K B : ℕ) :
    ∃ q : ℕ, q.Prime ∧ B < q ∧ ∀ k j : ℕ, 0 < k → k ≤ K → 0 < j →
      ¬ Nat.Prime (k * q ^ j + 1) := by
  obtain ⟨q, hq, hb, hm⟩ :=
    Nat.exists_prime_gt_modEq_one B (Nat.factorial_pos (K + 1)).ne'
  refine ⟨q, hq, hb, ?_⟩
  intro k j hk hK hj hp
  have hd : k + 1 ∣ (K + 1).factorial := Nat.dvd_factorial (Nat.succ_pos k) (by omega)
  have hcong := (hm.of_dvd hd).pow j
  rw [one_pow] at hcong
  have hdiv : k + 1 ∣ k * q ^ j + 1 := by
    have he := (hcong.mul_left k).add_right 1
    rw [mul_one] at he
    exact Nat.modEq_zero_iff_dvd.mp (he.trans (dvd_refl (k + 1)).modEq_zero_nat)
  have heq := (hp.dvd_iff_eq (by omega : k + 1 ≠ 1)).mp hdiv
  have hj' : 1 < q ^ j := by
    simpa using Nat.pow_lt_pow_right hq.one_lt hj
  have hl : k < k * q ^ j := by simpa using Nat.mul_lt_mul_of_pos_left hj' hk
  omega

end CarmichaelLab
