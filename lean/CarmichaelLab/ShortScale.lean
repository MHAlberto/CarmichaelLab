import CarmichaelLab.ExceptionalTransfer

namespace CarmichaelLab

theorem obstruction_count_zero {Q X : ℕ} (h : X < Q) : obstructionCount Q X = 0 := by
  classical
  unfold obstructionCount
  rw [Finset.card_eq_zero]
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro k hk
  obtain ⟨hi, ho⟩ := Finset.mem_filter.mp hk
  obtain ⟨hp, hl⟩ := Finset.mem_Icc.mp hi
  exact (not_lt_of_ge ((ho.le hp).trans hl)) h

/-- LEM-027. At the short scale there are no chain or multiple errors. -/
theorem short_scale_iff {q a : ℕ} (hq : Nat.Prime q) (ha : 2 ≤ a) :
    WinsAt q a (q ^ (a - 1) - 1) ↔ a - 1 ≤ progressionCount q (q ^ (a - 1) - 1) := by
  have hx : q ^ (a - 1) - 1 < q ^ (a - 1) :=
    Nat.sub_lt (pow_pos hq.pos _) Nat.zero_lt_one
  have hl := Nat.pow_le_pow_right hq.pos (Nat.sub_le a 1)
  unfold WinsAt
  rw [obstruction_count_zero (hx.trans_le hl), Nat.div_eq_of_lt hx]
  omega

theorem short_scale_of_witnesses {q a : ℕ} (hq : Nat.Prime q) (ha : 2 ≤ a)
    (s : Finset ℕ) (hcard : a - 1 ≤ s.card)
    (hs : ∀ k ∈ s, 0 < k ∧ k < q ^ (a - 1) ∧ Nat.Prime (q * k + 1)) :
    WinsAt q a (q ^ (a - 1) - 1) := by
  rw [short_scale_iff hq ha]
  apply hcard.trans
  apply Finset.card_le_card
  intro k hk
  obtain ⟨hp, hl, hpr⟩ := hs k hk
  exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hp, by omega⟩, hpr⟩

theorem remaining_pair_bounds {q a R : ℕ} (hq : Nat.Prime q) (ha : 2 ≤ a) (h : q ^ a < R) :
    q < R ∧ a < R := by
  have hle : q ≤ q ^ a := by
    simpa using Nat.pow_le_pow_right hq.pos (show 1 ≤ a by omega)
  exact ⟨hle.trans_lt h, (Nat.lt_pow_self hq.one_lt).trans h⟩

end CarmichaelLab
