import CarmichaelLab.Closure

namespace CarmichaelLab

def primesBelow (r : ℕ) := (Finset.range r).filter Nat.Prime
def primorialBelow (r : ℕ) := ∏ q ∈ primesBelow r, q

theorem dvd_phi_square (a : ℕ) : a ∣ (a ^ 2).totient := by
  rw [sq, Nat.totient_mul_of_dvd (dvd_refl a)]
  exact Nat.dvd_mul_right _ _

/-- LEM-010. At the least missing prime, the full primorial test must fail. -/
theorem pom_first_gap {n : ℕ} (h : SatisfiesPomeranceCondition n) :
    ∃ r : ℕ, r.Prime ∧ ¬ r ∣ n ∧ (∀ q : ℕ, q.Prime → q < r → q ∣ n) ∧
      ¬ r - 1 ∣ (primorialBelow r ^ 2).totient ∧ ¬ Squarefree (r - 1) := by
  have hex : ∃ p : ℕ, p.Prime ∧ ¬ p ∣ n := by
    obtain ⟨p, hl, hp⟩ := Nat.exists_infinite_primes (n + 1)
    exact ⟨p, hp, fun hd => (Nat.not_lt_of_ge (Nat.le_of_dvd h.1 hd)) hl⟩
  let r := Nat.find hex
  have hr : r.Prime ∧ ¬ r ∣ n := Nat.find_spec hex
  have hmin : ∀ q : ℕ, q.Prime → q < r → q ∣ n := by
    intro q hq hl
    by_contra hx
    exact Nat.find_min hex hl ⟨hq, hx⟩
  have hsub : primesBelow r ⊆ n.primeFactors := by
    intro q hq
    obtain ⟨hl, hp⟩ := Finset.mem_filter.mp hq
    exact Nat.mem_primeFactors.mpr ⟨hp, hmin q hp (Finset.mem_range.mp hl), h.1.ne'⟩
  have hd : primorialBelow r ∣ rad n :=
    Finset.prod_dvd_prod_of_subset _ _ (fun x => x) hsub
  have hf : ¬ r - 1 ∣ (primorialBelow r ^ 2).totient := by
    intro he
    have ht := Nat.totient_dvd_of_dvd ((pow_dvd_pow_of_dvd hd 2).trans (rad_sq_dvd_of_pom h))
    exact hr.2 ((dvd_pow_self r (by decide : 2 ≠ 0)).trans (h.2 r hr.1 (he.trans ht)))
  refine ⟨r, hr.1, hr.2, hmin, hf, ?_⟩
  intro hs
  have hs' : (r - 1).primeFactors ⊆ primesBelow r := by
    intro q hq
    have hl := Nat.le_of_dvd (Nat.sub_pos_of_lt hr.1.one_lt) (Nat.dvd_of_mem_primeFactors hq)
    have := hr.1.pos
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), Nat.prime_of_mem_primeFactors hq⟩
  have hd' := Finset.prod_dvd_prod_of_subset _ _ (fun x => x) hs'
  rw [Nat.prod_primeFactors_of_squarefree hs] at hd'
  exact hf (hd'.trans (dvd_phi_square (primorialBelow r)))

theorem no_pom_of_primorial_test
    (ht : ∀ r : ℕ, r.Prime → r - 1 ∣ (primorialBelow r ^ 2).totient) :
    ¬ ∃ n, SatisfiesPomeranceCondition n := by
  rintro ⟨n, h⟩
  obtain ⟨r, hr, _, _, hf, _⟩ := pom_first_gap h
  exact hf (ht r hr)

end CarmichaelLab
