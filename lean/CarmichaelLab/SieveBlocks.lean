import Mathlib.Data.Nat.Totient
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CarmichaelLab

open Finset

/-- Products in the disjoint ranges of LEM-022 have a unique representation. -/
theorem large_prime_mul_inj {z : ℕ} {P : Finset ℕ}
    (hp : ∀ p ∈ P, Nat.Prime p ∧ z < p) :
    Set.InjOn (fun t : ℕ × ℕ => t.1 * t.2) ↑(P ×ˢ Icc 1 z) := by
  rintro ⟨p, m⟩ hpm ⟨r, n⟩ hrn h
  obtain ⟨h1, _⟩ := mem_product.mp hpm
  obtain ⟨h2, h3⟩ := mem_product.mp hrn
  obtain ⟨hpr, hz⟩ := hp p h1
  obtain ⟨hn, hnz⟩ := mem_Icc.mp h3
  change p * m = r * n at h
  have hd : p ∣ r * n := ⟨m, h.symm⟩
  have he : p = r := by
    rcases hpr.dvd_mul.mp hd with hdiv | hdiv
    · exact ((Nat.dvd_prime (hp r h2).1).mp hdiv).resolve_left hpr.ne_one
    · exact (not_lt_of_ge ((Nat.le_of_dvd hn hdiv).trans hnz) hz).elim
  subst r
  rw [Nat.mul_left_cancel hpr.pos h]

/-- Finite packing inequality. The analytic input concerns the two interval sums. -/
theorem large_prime_mass {z y : ℕ} {P : Finset ℕ} (f : ℕ → ℝ)
    (hf : ∀ n, 0 ≤ f n) (hp : ∀ p ∈ P, Nat.Prime p ∧ z < p ∧ p ≤ y)
    (hm : ∀ p ∈ P, ∀ m ∈ Icc 1 z, f (p * m) = f p * f m) :
    (∑ p ∈ P, f p) * (∑ m ∈ Icc 1 z, f m) ≤ ∑ n ∈ Ioc z (y * z), f n := by
  let g := fun t : ℕ × ℕ => t.1 * t.2
  have hinj := large_prime_mul_inj (P := P) (z := z)
    (fun p h => ⟨(hp p h).1, (hp p h).2.1⟩)
  have hsub : ((P ×ˢ Icc 1 z).image g) ⊆ Ioc z (y * z) := by
    intro n hn
    obtain ⟨⟨p, m⟩, ht, rfl⟩ := mem_image.mp hn
    obtain ⟨h1, h2⟩ := mem_product.mp ht
    obtain ⟨hl, hu⟩ := mem_Icc.mp h2
    obtain ⟨_, hz, he⟩ := hp p h1
    exact mem_Ioc.mpr ⟨hz.trans_le (Nat.le_mul_of_pos_right p hl), Nat.mul_le_mul he hu⟩
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg (f := f) hsub (fun n _ _ => hf n))
  rw [sum_image hinj, sum_mul_sum, sum_product]
  exact le_of_eq (sum_congr rfl fun p h => sum_congr rfl fun m h' => (hm p h m h').symm)

/-- LEM-023 (5). Pointwise lower and upper sieve polynomials.
The error term only uses upper factors outside the distinguished block. -/
theorem sieve_blocks {ι : Type*} [DecidableEq ι] (s : Finset ι) (I U D : ι → ℝ)
    (hi : ∀ i, 0 ≤ I i) (hu : ∀ i, I i ≤ U i) (hd : ∀ i, U i - I i ≤ D i) :
    (∏ i ∈ s, U i) - (∑ i ∈ s, D i * ∏ j ∈ s.erase i, U j) ≤ (∏ i ∈ s, I i) ∧
    (∏ i ∈ s, I i) ≤ ∏ i ∈ s, U i := by
  refine ⟨?_, prod_le_prod₀ (fun i _ => hi i) (fun i _ => hu i)⟩
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s h ih =>
    have hU := (hi i).trans (hu i)
    have hP : 0 ≤ ∏ j ∈ s, I j := prod_nonneg fun j _ => hi j
    have hle : (∏ j ∈ s, I j) ≤ ∏ j ∈ s, U j :=
      prod_le_prod₀ (fun j _ => hi j) (fun j _ => hu j)
    have hs : (∑ k ∈ s, D k * ∏ j ∈ (insert i s).erase k, U j) =
        U i * (∑ k ∈ s, D k * ∏ j ∈ s.erase k, U j) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro k hk
      have hne : i ≠ k := by intro he; exact h (he.symm ▸ hk)
      have hn : i ∉ s.erase k := fun hx => h (mem_of_mem_erase hx)
      rw [erase_insert_of_ne hne, prod_insert hn, mul_left_comm]
    rw [prod_insert h, prod_insert h, sum_insert h, erase_insert h, hs]
    have he := mul_le_mul (hd i) hle hP ((sub_nonneg.mpr (hu i)).trans (hd i))
    linarith only [he, mul_le_mul_of_nonneg_left ih hU]

end CarmichaelLab
