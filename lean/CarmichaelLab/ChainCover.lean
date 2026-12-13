import CarmichaelLab.ChainCount

namespace CarmichaelLab

inductive PrimePath (p : ℕ) : ℕ → Prop
  | start (hp : p.Prime) : PrimePath p p
  | next {u t : ℕ} (path : PrimePath p u) (ht : t.Prime) (hd : u ∣ t - 1) :
      PrimePath p t

variable {Q X k d p t : ℕ}

theorem PrimePath.bounds (h : PrimePath p t) : p.Prime ∧ p ≤ t ∧ t.Prime := by
  induction h with
  | start hp => exact ⟨hp, le_rfl, hp⟩
  | next _ ht hd ih =>
    exact ⟨ih.1, ih.2.1.trans ((Nat.le_of_dvd (Nat.sub_pos_of_lt ht.one_lt) hd).trans
      (Nat.sub_le _ _)), ht⟩

def PowerSeed (Q d : ℕ) : Prop :=
  Q ≤ d ∧ ∃ r e : ℕ, r.Prime ∧ 2 ≤ e ∧ d = r ^ e

theorem ChainObstruction.witness (h : ChainObstruction Q k) (hk : 0 < k) :
    ∃ d : ℕ, PowerSeed Q d ∧ d ≤ k ∧
      (d ∣ k ∨ ∃ p t : ℕ, PrimePath p t ∧ d ∣ p - 1 ∧ t ∣ k) := by
  induction h with
  | @power k r e hr he hl hd =>
    exact ⟨r ^ e, ⟨hl, r, e, hr, he, rfl⟩, Nat.le_of_dvd hk hd, Or.inl hd⟩
  | @step k t ht hd _ ih =>
    obtain ⟨d, hseed, hle, hw⟩ := ih (Nat.sub_pos_of_lt ht.one_lt)
    refine ⟨d, hseed, hle.trans ((Nat.sub_le _ _).trans (Nat.le_of_dvd hk hd)), Or.inr ?_⟩
    rcases hw with hdt | ⟨p, u, hpath, hp, hu⟩
    · exact ⟨t, t, .start ht, hdt, hd⟩
    · exact ⟨p, t, .next hpath ht hu, hp, hd⟩

noncomputable def chainPrimes (p Y : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 Y).filter (PrimePath p)

noncomputable def seedSet (Q X : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 X).filter (PowerSeed Q)

noncomputable def seedCover (X d : ℕ) : Finset ℕ :=
  ((Finset.Icc 1 (X / d)).image (d * ·)) ∪
  ((Finset.Icc 1 (X / d)).biUnion fun j =>
    (Finset.Icc 1 X).biUnion fun m =>
      (chainPrimes (d * j + 1) (X / m)).image (m * ·))

theorem obstruction_in_cover (hQ : 0 < Q) (hk : k ∈ Finset.Icc 1 X)
    (h : ChainObstruction Q k) : k ∈ (seedSet Q X).biUnion (seedCover X) := by
  classical
  obtain ⟨hpos, hle⟩ := Finset.mem_Icc.mp hk
  obtain ⟨d, hs, hdk, hw⟩ := h.witness hpos
  have hd := hQ.trans_le hs.1
  refine Finset.mem_biUnion.mpr ⟨d, Finset.mem_filter.mpr
    ⟨Finset.mem_Icc.mpr ⟨hd, hdk.trans hle⟩, hs⟩, Finset.mem_union.mpr ?_⟩
  rcases hw with hdiv | ⟨p, t, hpath, hj, hm⟩
  · exact Or.inl (Finset.mem_image.mpr ⟨k / d, Finset.mem_Icc.mpr
      ⟨Nat.div_pos (Nat.le_of_dvd hpos hdiv) hd, Nat.div_le_div_right hle⟩,
      Nat.mul_div_cancel' hdiv⟩)
  obtain ⟨hp, hpt, ht⟩ := hpath.bounds
  have htx := (Nat.le_of_dvd hpos hm).trans hle
  have hjp := Nat.div_pos (Nat.le_of_dvd (Nat.sub_pos_of_lt hp.one_lt) hj) hd
  have hjx := Nat.div_le_div_right (c := d) ((Nat.sub_le p 1).trans (hpt.trans htx))
  have hmp := Nat.div_pos (Nat.le_of_dvd hpos hm) ht.pos
  have hmx := (Nat.div_le_self k t).trans hle
  have hty : t ≤ X / (k / t) := (Nat.le_div_iff_mul_le hmp).mpr
    ((Nat.mul_div_cancel' hm).le.trans hle)
  refine Or.inr (Finset.mem_biUnion.mpr ⟨(p - 1) / d, Finset.mem_Icc.mpr ⟨hjp, hjx⟩,
    Finset.mem_biUnion.mpr ⟨k / t, Finset.mem_Icc.mpr ⟨hmp, hmx⟩, ?_⟩⟩)
  rw [Nat.mul_div_cancel' hj, Nat.sub_add_cancel hp.pos]
  exact Finset.mem_image.mpr ⟨t, Finset.mem_filter.mpr
    ⟨Finset.mem_Icc.mpr ⟨ht.pos, hty⟩, hpath⟩, Nat.div_mul_cancel hm⟩

noncomputable def chainMajorant (Q X : ℕ) : ℕ :=
  ∑ d ∈ seedSet Q X, (X / d + ∑ j ∈ Finset.Icc 1 (X / d),
    ∑ m ∈ Finset.Icc 1 X, (chainPrimes (d * j + 1) (X / m)).card)

/-- LEM-020. Finite bound with all overcounting explicit. -/
theorem obstruction_count_le (hQ : 0 < Q) (X : ℕ) :
    obstructionCount Q X ≤ chainMajorant Q X := by
  classical
  have hsub : ((Finset.Icc 1 X).filter (ChainObstruction Q)) ⊆
      (seedSet Q X).biUnion (seedCover X) := by
    intro k hk
    obtain ⟨hi, ho⟩ := Finset.mem_filter.mp hk
    exact obstruction_in_cover hQ hi ho
  refine (Finset.card_le_card hsub).trans (Finset.card_biUnion_le.trans ?_)
  unfold chainMajorant
  apply Finset.sum_le_sum
  intro d _
  unfold seedCover
  refine (Finset.card_union_le _ _).trans (Nat.add_le_add ?_ ?_)
  · exact Finset.card_image_le.trans (by rw [Nat.card_Icc, Nat.add_sub_cancel])
  apply Finset.card_biUnion_le.trans
  apply Finset.sum_le_sum
  intro j _
  apply Finset.card_biUnion_le.trans
  exact Finset.sum_le_sum fun _ _ => Finset.card_image_le

theorem pom_chain_majorant {n q a : ℕ} (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (ha : 2 ≤ a) (hf : FirstNondivisor n.totient (q ^ a)) (X : ℕ) :
    progressionCount q X ≤ chainMajorant (q ^ a) X + X / q ^ (a - 1) + (a - 2) :=
  (pom_progression_count h hq ha hf X).trans
    (Nat.add_le_add_right (Nat.add_le_add_right (obstruction_count_le hf.1 X) _) _)

end CarmichaelLab
