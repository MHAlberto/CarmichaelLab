import CarmichaelLab.ChainAggregate
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp

namespace CarmichaelLab

open Finset

noncomputable def chainPower (D n : ℕ) : ℝ := (n : ℝ) ^ (-(1 / (D : ℝ)) - 1)

theorem chainPower_weight (D : ℕ) : ChainWeight (chainPower D) where
  nonneg n := Real.rpow_nonneg (Nat.cast_nonneg n) _
  anti := by
    intro a b ha hab
    apply Real.rpow_le_rpow_of_nonpos (by exact_mod_cast ha) (by exact_mod_cast hab)
    have h : 0 ≤ 1 / (D : ℝ) := by positivity
    linarith
  mult := by
    intro a b _ _
    unfold chainPower
    rw [Nat.cast_mul, Real.mul_rpow (Nat.cast_nonneg _) (Nat.cast_nonneg _)]
  norm := by
    intro a ha
    have hl : (1 : ℝ) ≤ a := by exact_mod_cast ha
    have hp : (0 : ℝ) < a := by positivity
    unfold chainPower
    rw [Real.rpow_sub hp, Real.rpow_one, mul_div_cancel₀ _ hp.ne']
    exact Real.rpow_le_one_of_one_le_of_nonpos hl (neg_nonpos.mpr (by positivity))

private lemma power_step {D : ℕ} (hD : 0 < D) {x : ℝ} (hx : 0 < x) :
    (x + 1) ^ (-(1 / (D : ℝ)) - 1) ≤ (D : ℝ) *
      (x ^ (-(1 / (D : ℝ))) - (x + 1) ^ (-(1 / (D : ℝ)))) := by
  let r : ℝ := -(1 / (D : ℝ))
  let u := x ^ r
  let v := (x + 1) ^ r
  have hu : 0 < u := Real.rpow_pos_of_pos hx _
  have hx1 : 0 < x + 1 := by positivity
  have hv : 0 < v := Real.rpow_pos_of_pos hx1 _
  have hd : (D : ℝ) ≠ 0 := by positivity
  have hr : r * (D : ℝ) = -1 := by unfold r; field_simp
  have he : (v / u) ^ D = x / (x + 1) := by
    unfold v u
    rw [div_pow, ← Real.rpow_mul_natCast hx1.le, ← Real.rpow_mul_natCast hx.le, hr,
      Real.rpow_neg_one, Real.rpow_neg_one]
    field_simp
  have hh := one_add_mul_le_pow (show -2 ≤ v / u - 1 by
    linarith only [div_pos hv hu]) D
  rw [show 1 + (v / u - 1) = v / u by ring, he] at hh
  have h := mul_le_mul_of_nonneg_right ((le_div_iff₀ hx1).mp hh) hu.le
  have hvu : v ≤ u := Real.rpow_le_rpow_of_nonpos hx (by linarith)
    (neg_nonpos.mpr (by positivity))
  rw [Real.rpow_sub hx1, Real.rpow_one]
  apply (div_le_iff₀ hx1).mpr
  change v ≤ (D : ℝ) * (u - v) * (x + 1)
  have hv' := div_mul_cancel₀ v hu.ne'
  linarith only [h, hvu, congrArg (fun t : ℝ => (D : ℝ) * (x + 1) * t) hv']

/-- Telescoping form of the harmonic estimate, valid down to Y = 1. -/
theorem chainPower_telescope {D Y : ℕ} (hd : 0 < D) (hy : 0 < Y) :
    (∑ j ∈ Icc 1 Y, chainPower D j) + (D : ℝ) * (Y : ℝ) ^ (-(1 / (D : ℝ))) ≤ 1 + D := by
  induction Y with
  | zero => omega
  | succ k ih =>
    by_cases hk : k = 0
    · subst k
      simp [chainPower]
    have hp : 0 < k := Nat.pos_of_ne_zero hk
    have he := power_step hd (show (0 : ℝ) < k by exact_mod_cast hp)
    rw [sum_Icc_succ_top (by omega), Nat.cast_succ]
    unfold chainPower
    rw [Nat.cast_succ]
    unfold chainPower at ih
    linarith only [he, ih hp]

theorem chainPower_sum {D : ℕ} (hd : 0 < D) (Y : ℕ) :
    ∑ j ∈ Icc 1 Y, chainPower D j ≤ 1 + (D : ℝ) := by
  by_cases hy : Y = 0
  · subst Y
    simp
    positivity
  exact (le_add_of_nonneg_right (by positivity)).trans
    (chainPower_telescope hd (Nat.pos_of_ne_zero hy))

theorem chainPower_tail {D y : ℕ} (hd : 0 < D) (hy : 0 < y) (Y : ℕ) :
    ∑ j ∈ Ioc y Y, chainPower D j ≤ (D : ℝ) * (y : ℝ) ^ (-(1 / (D : ℝ))) := by
  by_cases h : y ≤ Y
  · suffices (∑ j ∈ Ioc y Y, chainPower D j) +
        (D : ℝ) * (Y : ℝ) ^ (-(1 / (D : ℝ))) ≤
        (D : ℝ) * (y : ℝ) ^ (-(1 / (D : ℝ))) from
      (le_add_of_nonneg_right (by positivity)).trans this
    induction Y, h using Nat.le_induction with
    | base => simp
    | succ k hk ih =>
      have he := power_step hd (show (0 : ℝ) < k by exact_mod_cast hy.trans_le hk)
      rw [sum_Ioc_succ_top hk, Nat.cast_succ]
      unfold chainPower at ih ⊢
      rw [Nat.cast_succ]
      linarith only [he, ih]
  · rw [Ioc_eq_empty_of_le (not_le.mp h).le, sum_empty]
    positivity

/-- The unit 1 is retained even when the tail is empty. -/
theorem chainPower_coprime {D y W : ℕ} (hd : 0 < D) (hy : 0 < y)
    (hs : ∀ r : ℕ, r.Prime → r ≤ y → r ∣ W) (Y : ℕ) :
    ∑ j ∈ Icc 1 Y with Nat.Coprime j W, chainPower D j ≤
      1 + (D : ℝ) * (y : ℝ) ^ (-(1 / (D : ℝ))) := by
  have hsub : ((Icc 1 Y).filter fun j => Nat.Coprime j W) ⊆ insert 1 (Ioc y Y) := by
    intro j hj
    obtain ⟨hi, hc⟩ := mem_filter.mp hj
    obtain ⟨hl, hu⟩ := mem_Icc.mp hi
    by_cases hj1 : j = 1
    · exact mem_insert.mpr (Or.inl hj1)
    refine mem_insert.mpr (Or.inr (mem_Ioc.mpr ⟨?_, hu⟩))
    by_contra! h
    have hp := Nat.minFac_prime hj1
    have hm := Nat.minFac_dvd j
    exact Nat.not_coprime_of_dvd_of_dvd hp.one_lt hm
      (hs _ hp ((Nat.le_of_dvd hl hm).trans h)) hc
  refine (sum_le_sum_of_subset_of_nonneg hsub
    (fun i _ _ => (chainPower_weight D).nonneg i)).trans ?_
  rw [sum_insert (show 1 ∉ Ioc y Y by simp only [mem_Ioc]; omega)]
  have ho : chainPower D 1 = 1 := by simp [chainPower]
  rw [ho]
  exact add_le_add le_rfl (chainPower_tail hd hy Y)

theorem chainPower_cutoff {D W : ℕ} (hd : 0 < D)
    (hs : ∀ r : ℕ, r.Prime → r ≤ (4 * D ^ 2) ^ D → r ∣ W) (Y : ℕ) :
    ∑ j ∈ Icc 1 Y with Nat.Coprime j W, chainPower D j ≤
      1 + 1 / (4 * (D : ℝ)) := by
  refine (chainPower_coprime hd (by positivity) hs Y).trans (le_of_eq ?_)
  push_cast
  have hd' : (D : ℝ) ≠ 0 := by positivity
  rw [← Real.rpow_natCast_mul (by positivity : (0 : ℝ) ≤ 4 * (D : ℝ) ^ 2),
    show (D : ℝ) * -(1 / (D : ℝ)) = -1 by field_simp, Real.rpow_neg_one]
  field_simp

def chainUnits (W : ℕ) := (range W).filter fun a => Nat.Coprime a W

/-- Only the column estimates and prime support of the modulus are inputs.
The exponent, allowed residues and harmonic cost are all fixed here. -/
theorem obstruction_power_of_columns {D W Q X : ℕ} (hd : 0 < D) (hQ : 0 < Q)
    (hw : 1 < W) (hs : ∀ r : ℕ, r.Prime → r ∣ W → r ≤ Q)
    (hc : ∀ Y, 0 < Y → Y ≤ X → ∀ b ∈ chainUnits W,
      (4 * (D : ℝ) + 4) * chainColumn (chainUnits W) Y W b (chainPower D) ≤
        4 * (D : ℝ) + 1) :
    (obstructionCount Q X : ℝ) * chainPower D X ≤
      (1 + ((chainUnits W).card : ℝ) * (4 * D) * (1 + D) ^ 2) *
        ∑ d ∈ seedSet Q X, chainPower D d := by
  have hne : (chainUnits W).Nonempty :=
    ⟨1, mem_filter.mpr ⟨mem_range.mpr hw, Nat.coprime_one_left _⟩⟩
  have ha : ∀ u > Q, Nat.Prime u → u % W ∈ chainUnits W := by
    intro u hu hp
    have h := hp.coprime_iff_not_dvd.mpr (fun h => (not_le.mpr hu) (hs u hp h))
    refine mem_filter.mpr ⟨mem_range.mpr (Nat.mod_lt _ (by omega)), ?_⟩
    rw [Nat.coprime_iff_gcd_eq_one, ← Nat.gcd_rec]
    exact h.symm.gcd_eq_one
  exact obstruction_of_columns (chainPower_weight D) hQ hne ha (by positivity)
    (fun Y hy hyx b hb => chain_column_gap (by exact_mod_cast hd) (hc Y hy hyx b hb))
    (by positivity) (fun Y _ => chainPower_sum hd Y)

end CarmichaelLab
