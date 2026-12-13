import CarmichaelLab.Deficit
import CarmichaelLab.Dyadic

namespace CarmichaelLab

variable {n q a : ℕ}

/-- LEM-013. The first nondivisor of the totient cannot be a power of 2. -/
theorem pom_not_dyadic (h : SatisfiesPomeranceCondition n)
    (hf : FirstNondivisor n.totient (2 ^ a)) : False := by
  have h2 := pom_tail_dvd h Nat.prime_two (by simp)
  apply hf.2.1
  refine (dyadic_product a).trans (pom_product_dvd h h2 ?_)
  intro p hp
  obtain ⟨hr, hpr⟩ := Finset.mem_filter.mp hp
  have := Finset.mem_range.mp hr
  have hl := Nat.sub_pos_of_lt hpr.one_lt
  exact ⟨hpr, hf.2.2 _ hl (by omega)⟩

/-- Candidate p = 1 + q*k with exactly one q in its predecessor. -/
def ProgressionPrime (q a p : ℕ) : Prop :=
  p.Prime ∧ ∃ k : ℕ, 0 < k ∧ k < q ^ a ∧ ¬ q ∣ k ∧ p - 1 = q * k

/-- LEM-014. A conditional counting obstruction, with distinct primes. -/
theorem pom_progression_bound (h : SatisfiesPomeranceCondition n)
    (hq : q.Prime) (ha : 2 ≤ a) (hf : FirstNondivisor n.totient (q ^ a))
    (s : Finset ℕ) (hs : ∀ p ∈ s, ProgressionPrime q a p) : s.card + 1 < a := by
  have hlt : q < q ^ a := by
    simpa using Nat.pow_lt_pow_right hq.one_lt (show 1 < a by omega)
  have hd := hf.2.2 _ hq.pos hlt
  have ht := pom_tail_dvd h hq (hf.2.2 _ (Nat.sub_pos_of_lt hq.one_lt) (by omega))
  have hD : q * predProduct s ∣ n.totient := by
    apply pom_product_dvd h ht
    intro p hp
    obtain ⟨hpr, k, hk, hl, hx, he⟩ := hs p hp
    refine ⟨hpr, ?_⟩
    rw [he]
    exact (hq.coprime_iff_not_dvd.mpr hx).mul_dvd_of_dvd_of_dvd hd (hf.2.2 k hk hl)
  have hpow : q ^ s.card ∣ predProduct s := by
    rw [← Finset.prod_const]
    apply Finset.prod_dvd_prod_of_dvd
    intro p hp
    obtain ⟨_, k, _, _, _, he⟩ := hs p hp
    exact ⟨k, he⟩
  by_contra! hle
  apply hf.2.1
  refine (pow_dvd_pow q hle).trans ?_
  rw [pow_succ']
  exact (mul_dvd_mul_left q hpow).trans hD

/-- HYP-002 is an explicit hypothesis, not a declaration of existence. -/
def ProgressionSupply : Prop :=
  ∀ q a : ℕ, q.Prime → q ≠ 2 → 2 ≤ a →
    ∃ s : Finset ℕ, a ≤ s.card + 1 ∧ ∀ p ∈ s, ProgressionPrime q a p

theorem no_pom_of_progression_supply (hsup : ProgressionSupply) :
    ¬ ∃ n, SatisfiesPomeranceCondition n := by
  rintro ⟨n, h⟩
  obtain ⟨q, a, hq, ha, hf⟩ := pom_phi_gap h
  have hx : q ≠ 2 := by
    rintro rfl
    exact pom_not_dyadic h hf
  obtain ⟨s, hs, ht⟩ := hsup q a hq hx ha
  exact (Nat.not_lt_of_ge hs) (pom_progression_bound h hq ha hf s ht)

end CarmichaelLab
