import CarmichaelLab.Progressions

namespace CarmichaelLab

def SmallPrimePowers (Q k : ℕ) : Prop :=
  0 < k ∧ ∀ p e : ℕ, p.Prime → p ^ e ∣ k → p ^ e < Q

theorem SmallPrimePowers.dvd {Q k b : ℕ} (h : SmallPrimePowers Q k)
    (hf : FirstNondivisor b Q) : k ∣ b := by
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  exact fun p e hp hd => hf.2.2 _ (pow_pos hp.pos e) (h.2 p e hp hd)

def WeightedPrime (q a p j : ℕ) : Prop :=
  p.Prime ∧ 0 < j ∧ j < a ∧ ∃ k : ℕ, SmallPrimePowers (q ^ a) k ∧
    ¬ q ∣ k ∧ p - 1 = q ^ j * k

/-- LEM-016. Both the weight and the cofactor can exceed the limits
of the unweighted test. -/
theorem pom_weighted_bound {n q a : ℕ} (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (ha : 2 ≤ a) (hf : FirstNondivisor n.totient (q ^ a))
    (s : Finset ℕ) (w : ℕ → ℕ) (hs : ∀ p ∈ s, WeightedPrime q a p (w p)) :
    (∑ p ∈ s, w p) + 1 < a := by
  have hlt : q < q ^ a := by
    simpa using Nat.pow_lt_pow_right hq.one_lt (show 1 < a by omega)
  have ht := pom_tail_dvd h hq (hf.2.2 _ (Nat.sub_pos_of_lt hq.one_lt) (by omega))
  have hD : q * predProduct s ∣ n.totient := by
    apply pom_product_dvd h ht
    intro p hp
    obtain ⟨hpr, _, hj, k, hk, hx, he⟩ := hs p hp
    refine ⟨hpr, ?_⟩
    rw [he]
    have hc := (hq.coprime_iff_not_dvd.mpr hx).pow_left (w p)
    exact hc.mul_dvd_of_dvd_of_dvd
      (hf.2.2 _ (pow_pos hq.pos _) (Nat.pow_lt_pow_right hq.one_lt hj)) (hk.dvd hf)
  have hpow : q ^ (∑ p ∈ s, w p) ∣ predProduct s := by
    rw [← Finset.prod_pow_eq_pow_sum]
    apply Finset.prod_dvd_prod_of_dvd
    intro p hp
    obtain ⟨_, _, _, k, _, _, he⟩ := hs p hp
    exact ⟨k, he⟩
  by_contra! hle
  apply hf.2.1
  refine (pow_dvd_pow q hle).trans ?_
  rw [pow_succ']
  exact (mul_dvd_mul_left q hpow).trans hD

def WeightedSupply : Prop :=
  ∀ q a : ℕ, q.Prime → q ≠ 2 → 2 ≤ a →
    ∃ (s : Finset ℕ) (w : ℕ → ℕ), a ≤ (∑ p ∈ s, w p) + 1 ∧
      ∀ p ∈ s, WeightedPrime q a p (w p)

theorem weighted_of_progression_supply (h : ProgressionSupply) : WeightedSupply := by
  intro q a hq hx ha
  obtain ⟨s, hl, hs⟩ := h q a hq hx ha
  refine ⟨s, fun _ => 1, by simpa using hl, ?_⟩
  intro p hp
  obtain ⟨hpr, k, hk, hk', hnd, he⟩ := hs p hp
  refine ⟨hpr, Nat.zero_lt_one, ha, k, ⟨hk, ?_⟩, hnd, by simpa using he⟩
  exact fun r e _ hd => lt_of_le_of_lt (Nat.le_of_dvd hk hd) hk'

theorem no_pom_of_weighted_supply (hsup : WeightedSupply) :
    ¬ ∃ n, SatisfiesPomeranceCondition n := by
  rintro ⟨n, h⟩
  obtain ⟨q, a, hq, ha, hf⟩ := pom_phi_gap h
  have hx : q ≠ 2 := by
    rintro rfl
    exact pom_not_dyadic h hf
  obtain ⟨s, w, hs, ht⟩ := hsup q a hq hx ha
  exact (Nat.not_lt_of_ge hs) (pom_weighted_bound h hq ha hf s w ht)

end CarmichaelLab
