import CarmichaelLab.ChainCover
import CarmichaelLab.ClosureExample

namespace CarmichaelLab

/-- Uniform version of LEM-017 for a whole interval, independent of Pomerance. -/
theorem missing_count_le {b Q : ℕ} (hc : PredClosed b) (hf : FirstNondivisor b Q)
    (X : ℕ) :
    ((Finset.Icc 1 X).filter fun k => ¬ k ∣ b).card ≤ chainMajorant Q X := by
  classical
  apply le_trans _ (obstruction_count_le hf.1 X)
  apply Finset.card_le_card
  intro k hk
  obtain ⟨hi, hd⟩ := Finset.mem_filter.mp hk
  exact Finset.mem_filter.mpr ⟨hi, obstruction_of_not_dvd hc hf (Finset.mem_Icc.mp hi).1 hd⟩

theorem unique_tail_missing_count {n Q : ℕ} (h : IsCarmichaelCounterexample n)
    (hf : FirstNondivisor (tailFactor n) Q) (X : ℕ) :
    ((Finset.Icc 1 X).filter fun k => ¬ k ∣ tailFactor n).card ≤ chainMajorant Q X :=
  missing_count_le (predClosed_of_unique h) hf X

/-- FAIL-008. A genuine obstruction need not mean that a factor is absent. -/
theorem obstruction_not_converse :
    ∃ b : ℕ, 0 < b ∧ PredClosed b ∧ FirstNondivisor b 4 ∧
      ChainObstruction 4 97 ∧ 97 ∣ b := by
  refine ⟨1806 * 97, by decide, ?_, ⟨by decide, by decide, ?_⟩, ?_, by decide⟩
  · intro p hp hd
    obtain ⟨s, t, hs, ht, he⟩ := Nat.dvd_mul.mp hd
    rcases (Nat.dvd_prime (by norm_num : Nat.Prime 97)).mp ht with rfl | rfl
    · rw [mul_one] at he
      exact dvd_mul_of_dvd_left (weak_closure_1806.2.1 p hp (he ▸ hs)) _
    rw [show 1806 = 2 * (3 * (7 * 43)) by decide] at hs
    obtain ⟨a, u, ha, hu, rfl⟩ := Nat.dvd_mul.mp hs
    obtain ⟨b, v, hb, hv, rfl⟩ := Nat.dvd_mul.mp hu
    obtain ⟨c, d, hc, hd', rfl⟩ := Nat.dvd_mul.mp hv
    have hpos := hp.pos
    have h : p = a * (b * (c * d)) * 97 + 1 := by omega
    subst p
    rcases (Nat.dvd_prime (by decide : Nat.Prime 2)).mp ha with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 3)).mp hb with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 7)).mp hc with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 43)).mp hd' with rfl | rfl <;>
      norm_num at hp
  · intro k hk hl
    have he : k = 1 ∨ k = 2 ∨ k = 3 := by omega
    rcases he with rfl | rfl | rfl <;> decide
  · exact .step (by norm_num : Nat.Prime 97) (dvd_refl 97)
      (.power (r := 2) (e := 2) Nat.prime_two le_rfl le_rfl (by decide))

end CarmichaelLab
