import CarmichaelLab.Closure
import Mathlib.Tactic.NormNum.Prime

namespace CarmichaelLab

/-- FAIL-003. Closure using squarefree predecessors alone is possible. -/
theorem weak_closure_1806 :
    Squarefree (1806 : ℕ) ∧
    (∀ p : ℕ, p.Prime → p - 1 ∣ 1806 → p ∣ 1806) ∧
    (5 - 1 : ℕ) ∣ (1806 ^ 2 : ℕ).totient ∧ ¬ (5 : ℕ) ∣ 1806 := by
  refine ⟨?_, ?_, ?_, by decide⟩
  · rw [show 1806 = 2 * (3 * (7 * 43)) by decide, Nat.squarefree_mul_iff,
      Nat.squarefree_mul_iff, Nat.squarefree_mul_iff]
    refine ⟨by decide, ?_, by decide, ?_, by decide, ?_, ?_⟩ <;>
      exact (Nat.prime_iff.mp (by decide)).squarefree
  · intro p hp hd
    rw [show 1806 = 2 * (3 * (7 * 43)) by decide] at hd
    obtain ⟨a, t, ha, ht, hat⟩ := Nat.dvd_mul.mp hd
    obtain ⟨b, v, hb, hv, rfl⟩ := Nat.dvd_mul.mp ht
    obtain ⟨c, d, hc, hd', rfl⟩ := Nat.dvd_mul.mp hv
    have hpos := hp.pos
    have he : p = a * (b * (c * d)) + 1 := by omega
    subst p
    rcases (Nat.dvd_prime (by decide : Nat.Prime 2)).mp ha with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 3)).mp hb with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 7)).mp hc with rfl | rfl <;>
      rcases (Nat.dvd_prime (by decide : Nat.Prime 43)).mp hd' with rfl | rfl <;>
      first | decide | norm_num at hp
  · have h21 : 21 ∣ 1806 ^ 2 := by decide
    have he : (21 : ℕ).totient = 12 := by
      rw [show (21 : ℕ) = 3 * 7 by decide, Nat.totient_mul (by decide : Nat.Coprime 3 7),
        Nat.totient_prime (by decide : Nat.Prime 3), Nat.totient_prime (by decide : Nat.Prime 7)]
    exact (show 5 - 1 ∣ (21 : ℕ).totient by rw [he]; decide).trans (Nat.totient_dvd_of_dvd h21)

/-- The mixed exchange removes 3, adds 13 and lowers the exponent of 2. -/
theorem mixed_1806 : HasTotientPartner (1806 ^ 2) := by
  let b : ℕ := 2 * 7 ^ 2 * 43 ^ 2
  refine ⟨13 * b, by unfold b; decide, by unfold b; decide, ?_⟩
  have h : 1806 ^ 2 = 3 ^ (1 + 1) * (2 * b) := by unfold b; decide
  rw [h, Nat.totient_mul_of_prime_of_not_dvd (by decide : Nat.Prime 13)
      (by unfold b; decide : ¬ 13 ∣ b),
    Nat.totient_mul (by unfold b; decide : Nat.Coprime (3 ^ (1 + 1)) (2 * b)),
    Nat.totient_prime_pow_succ (by decide : Nat.Prime 3),
    Nat.totient_mul_of_dvd (by unfold b; decide : 2 ∣ b), ← mul_assoc]
  rfl

end CarmichaelLab
