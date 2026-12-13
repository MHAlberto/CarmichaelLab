import CarmichaelLab.Closure
import Mathlib.Data.Nat.Factorization.Basic

namespace CarmichaelLab

/-- Least positive integer which does not divide b. -/
def FirstNondivisor (b Q : ℕ) : Prop :=
  0 < Q ∧ ¬ Q ∣ b ∧ ∀ k : ℕ, 0 < k → k < Q → k ∣ b

/-- LEM-011. The quadratic family from the first session has one prime base. -/
theorem quadratic_case {q : ℕ} (hq : q.Prime) (hr : Nat.Prime (2 * q ^ 2 + 1)) :
    q = 3 ∧ ∃ k : ℕ, 1 ≤ k ∧ k < q ∧ Nat.Prime (2 * k * q + 1) := by
  have h3 : 3 ∣ q := by
    by_contra hx
    have hmod : q % 3 = 1 ∨ q % 3 = 2 := by omega
    have hd : 3 ∣ 2 * q ^ 2 + 1 := by
      rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.mul_mod, Nat.pow_mod]
      rcases hmod with h | h <;> rw [h]
    have he := (hr.dvd_iff_eq (by decide : 3 ≠ 1)).mp hd
    have hl : 2 ^ 2 ≤ q ^ 2 := Nat.pow_le_pow_left hq.two_le _
    omega
  have he := (hq.dvd_iff_eq (by decide : 3 ≠ 1)).mp h3
  subst q
  exact ⟨rfl, 1, by decide, by decide, by decide⟩

theorem first_nondivisor_exists {b : ℕ} (hb : 0 < b) : ∃ Q, FirstNondivisor b Q := by
  have hex : ∃ k : ℕ, 0 < k ∧ ¬ k ∣ b :=
    ⟨b + 1, Nat.succ_pos _, fun h => (Nat.not_succ_le_self b) (Nat.le_of_dvd hb h)⟩
  have hs := Nat.find_spec hex
  refine ⟨Nat.find hex, hs.1, hs.2, ?_⟩
  intro k hk hl
  by_contra h
  exact Nat.find_min hex hl ⟨hk, h⟩

theorem first_nondivisor_power {b Q : ℕ} (h : FirstNondivisor b Q)
    (hc : ∀ p : ℕ, p.Prime → p - 1 ∣ b → p ∣ b) :
    ∃ q a : ℕ, q.Prime ∧ 2 ≤ a ∧ Q = q ^ a := by
  have hx := h.2.1
  rw [Nat.dvd_iff_prime_pow_dvd_dvd] at hx
  push Not at hx
  obtain ⟨q, a, hq, hd, hn⟩ := hx
  have he : Q = q ^ a := by
    have hl := Nat.le_of_dvd h.1 hd
    exact le_antisymm (le_of_not_gt fun ht => hn (h.2.2 _ (pow_pos hq.pos _) ht)) hl
  refine ⟨q, a, hq, ?_, he⟩
  by_contra hs
  have ha : a = 0 ∨ a = 1 := by omega
  rcases ha with rfl | rfl
  · exact hn (by simp)
  · rw [pow_one] at he hn
    exact hn (hc q hq (h.2.2 _ (Nat.sub_pos_of_lt hq.one_lt) (by rw [he]; have := hq.pos; omega)))

theorem counterexample_tail_gap {n : ℕ} (h : IsCarmichaelCounterexample n) :
    ∃ q a : ℕ, q.Prime ∧ 2 ≤ a ∧ FirstNondivisor (tailFactor n) (q ^ a) := by
  obtain ⟨Q, hQ⟩ := first_nondivisor_exists (tail_pos h.1)
  obtain ⟨q, a, hq, ha, rfl⟩ := first_nondivisor_power hQ
    (fun p hp hd => (prime_dvd_tail_iff hp h.1).mpr (forced_square h hp hd))
  exact ⟨q, a, hq, ha, hQ⟩

theorem pom_tail_dvd {n q : ℕ} (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (hd : q - 1 ∣ n.totient) : q ∣ tailFactor n :=
  (prime_dvd_tail_iff hq h.1).mpr (h.2 q hq hd)

theorem pom_phi_gap {n : ℕ} (h : SatisfiesPomeranceCondition n) :
    ∃ q a : ℕ, q.Prime ∧ 2 ≤ a ∧ FirstNondivisor n.totient (q ^ a) := by
  obtain ⟨Q, hQ⟩ := first_nondivisor_exists (Nat.totient_pos.mpr h.1)
  obtain ⟨q, a, hq, ha, rfl⟩ := first_nondivisor_power hQ (by
    intro p hp hd
    rw [phi_expr]
    exact dvd_mul_of_dvd_left (pom_tail_dvd h hp hd) _)
  exact ⟨q, a, hq, ha, hQ⟩

theorem pom_product_dvd {n d : ℕ} {s : Finset ℕ} (h : SatisfiesPomeranceCondition n)
    (hd : d ∣ tailFactor n) (hs : ∀ p ∈ s, Nat.Prime p ∧ p - 1 ∣ n.totient) :
    d * predProduct s ∣ n.totient := by
  have hsub : s ⊆ n.primeFactors := by
    intro p hp
    obtain ⟨hpr, ht⟩ := hs p hp
    exact Nat.mem_primeFactors.mpr ⟨hpr, (pom_tail_dvd h hpr ht).trans (tail_dvd n), h.1.ne'⟩
  rw [phi_expr]
  exact mul_dvd_mul hd (Finset.prod_dvd_prod_of_subset _ _ (fun x => x - 1) hsub)

end CarmichaelLab
