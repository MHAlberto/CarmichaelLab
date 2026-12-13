import CarmichaelLab.ChainObstruction

namespace CarmichaelLab

variable {n q a : ℕ}

/-- Number of positive multipliers up to X giving a prime. -/
def progressionCount (q X : ℕ) :=
  ((Finset.Icc 1 X).filter fun k => Nat.Prime (q * k + 1)).card

noncomputable def obstructionCount (Q X : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc 1 X).filter (ChainObstruction Q)).card

theorem pom_admissible_card (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (ha : 2 ≤ a) (hf : FirstNondivisor n.totient (q ^ a))
    (s : Finset ℕ) (hs : ∀ k ∈ s, Nat.Prime (q * k + 1) ∧ q * k ∣ n.totient) :
    s.card ≤ a - 2 := by
  have hlt : q < q ^ a := by
    simpa using Nat.pow_lt_pow_right hq.one_lt (show 1 < a by omega)
  have ht := pom_tail_dvd h hq (hf.2.2 _ (Nat.sub_pos_of_lt hq.one_lt) (by omega))
  let f := fun k : ℕ => q * k + 1
  have hinj : Function.Injective f :=
    fun _ _ he => Nat.mul_left_cancel hq.pos (Nat.succ.inj he)
  have hD : q * predProduct (s.image f) ∣ n.totient := by
    apply pom_product_dvd h ht
    intro p hp
    obtain ⟨k, hk, rfl⟩ := Finset.mem_image.mp hp
    exact hs k hk
  have hpow : q ^ (s.image f).card ∣ predProduct (s.image f) := by
    rw [← Finset.prod_const]
    apply Finset.prod_dvd_prod_of_dvd
    intro p hp
    obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hp
    exact Nat.dvd_mul_right q k
  rw [Finset.card_image_of_injective s hinj] at hpow
  by_contra! hle
  apply hf.2.1
  refine (pow_dvd_pow q (show a ≤ s.card + 1 by omega)).trans ?_
  rw [pow_succ']
  exact (mul_dvd_mul_left q hpow).trans hD

/-- LEM-019. No coprimality restriction on the multiplier. -/
theorem pom_progression_count (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (ha : 2 ≤ a) (hf : FirstNondivisor n.totient (q ^ a)) (X : ℕ) :
    progressionCount q X ≤ obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) := by
  classical
  let I := Finset.Icc 1 X
  let S := I.filter fun k => Nat.Prime (q * k + 1)
  let D := I.filter (ChainObstruction (q ^ a))
  let d := q ^ (a - 1)
  let F := (Finset.Icc 1 (X / d)).image (d * ·)
  let G := S.filter fun k => q * k ∣ n.totient
  have hG : G.card ≤ a - 2 := by
    apply pom_admissible_card h hq ha hf
    intro k hk
    obtain ⟨hs, hd⟩ := Finset.mem_filter.mp hk
    exact ⟨(Finset.mem_filter.mp hs).2, hd⟩
  have hF : F.card ≤ X / d :=
    Finset.card_image_le.trans (by rw [Nat.card_Icc, Nat.add_sub_cancel])
  have hsub : S ⊆ D ∪ F ∪ G := by
    intro k hks
    apply Finset.mem_union.mpr
    by_cases hd : q * k ∣ n.totient
    · exact Or.inr (Finset.mem_filter.mpr ⟨hks, hd⟩)
    left
    have hi := (Finset.mem_filter.mp hks).1
    obtain ⟨hk, hu⟩ := Finset.mem_Icc.mp hi
    apply Finset.mem_union.mpr
    rcases progression_obstruction (predClosed_of_pom h) hf hq ha hk hd with ho | hm
    · exact Or.inl (Finset.mem_filter.mpr ⟨hi, ho⟩)
    · have hl : d ≤ k := Nat.le_of_dvd hk hm
      exact Or.inr (Finset.mem_image.mpr ⟨k / d, Finset.mem_Icc.mpr
        ⟨Nat.div_pos hl (pow_pos hq.pos _), Nat.div_le_div_right hu⟩, Nat.mul_div_cancel' hm⟩)
  change S.card ≤ D.card + X / d + (a - 2)
  exact (Finset.card_le_card hsub).trans ((Finset.card_union_le _ _).trans
    (Nat.add_le_add ((Finset.card_union_le D F).trans (Nat.add_le_add_left hF _)) hG))

def ChainSupply : Prop :=
  ∀ q a : ℕ, q.Prime → q ≠ 2 → 2 ≤ a → ∃ X : ℕ,
    obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) < progressionCount q X

theorem no_pom_of_chain_supply (hs : ChainSupply) :
    ¬ ∃ n, SatisfiesPomeranceCondition n := by
  rintro ⟨n, h⟩
  obtain ⟨q, a, hq, ha, hf⟩ := pom_phi_gap h
  have hx : q ≠ 2 := by
    rintro rfl
    exact pom_not_dyadic h hf
  obtain ⟨X, hl⟩ := hs q a hq hx ha
  exact (Nat.not_lt_of_ge (pom_progression_count h hq ha hf X)) hl

end CarmichaelLab
