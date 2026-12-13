import CarmichaelLab.ChainWeights
import Mathlib.Tactic.Positivity

namespace CarmichaelLab

open Finset

/-- Properties required of a weight on positive integers. -/
structure ChainWeight (w : ℕ → ℝ) : Prop where
  nonneg : ∀ n, 0 ≤ w n
  anti : ∀ {a b : ℕ}, 0 < a → a ≤ b → w b ≤ w a
  mult : ∀ {a b : ℕ}, 0 < a → 0 < b → w (a * b) = w a * w b
  norm : ∀ {a : ℕ}, 0 < a → (a : ℝ) * w a ≤ 1

variable {w : ℕ → ℝ} {Q X : ℕ} {F Z : ℝ}

private lemma div_weight (hw : ChainWeight w) {m : ℕ} (hm : 0 < m) (hle : m ≤ X) :
    w X ≤ w (X / m) * w m := by
  have hy := Nat.div_pos hle hm
  rw [← hw.mult hy hm]
  exact hw.anti (Nat.mul_pos hy hm) (Nat.div_mul_le_self _ _)

/-- The two finite sums over multipliers cost at most Z squared. -/
theorem obstruction_weight_bound (hw : ChainWeight w) (hQ : 0 < Q)
    (hf : 0 ≤ F) (hz : 0 ≤ Z)
    (hs : ∀ Y ≤ X, ∑ j ∈ Icc 1 Y, w j ≤ Z)
    (ht : ∀ p > Q, ∀ Y, 0 < Y → Y ≤ X →
      (chainPrimes p Y).card * w Y ≤ F * w p) :
    (obstructionCount Q X : ℝ) * w X ≤ (1 + F * Z ^ 2) * ∑ d ∈ seedSet Q X, w d := by
  classical
  have hle : (obstructionCount Q X : ℝ) ≤ (chainMajorant Q X : ℝ) := by
    exact_mod_cast obstruction_count_le hQ X
  refine (mul_le_mul_of_nonneg_right hle (hw.nonneg X)).trans ?_
  unfold chainMajorant
  rw [Nat.cast_sum, sum_mul, mul_sum]
  apply sum_le_sum
  intro d hd
  obtain ⟨hdi, hseed⟩ := mem_filter.mp hd
  obtain ⟨hd1, hdx⟩ := mem_Icc.mp hdi
  have hr := Nat.div_pos hdx hd1
  have hdir : (↑(X / d) : ℝ) * w X ≤ w d := by
    calc
      _ ≤ (↑(X / d) : ℝ) * (w (X / d) * w d) :=
        mul_le_mul_of_nonneg_left (div_weight hw hd1 hdx) (Nat.cast_nonneg _)
      _ = _ := (mul_assoc _ _ _).symm
      _ ≤ 1 * w d := mul_le_mul_of_nonneg_right (hw.norm hr) (hw.nonneg _)
      _ = _ := one_mul _
  rw [Nat.cast_add, add_mul, add_mul, one_mul, Nat.cast_sum, sum_mul]
  refine add_le_add hdir ?_
  calc
    _ ≤ ∑ j ∈ Icc 1 (X / d), ∑ m ∈ Icc 1 X, F * w d * w j * w m := by
      apply sum_le_sum
      intro j hj
      have hj1 := (mem_Icc.mp hj).1
      have hp : Q < d * j + 1 :=
        Nat.lt_succ_of_le (hseed.1.trans (Nat.le_mul_of_pos_right d hj1))
      rw [Nat.cast_sum, sum_mul]
      apply sum_le_sum
      intro m hm
      obtain ⟨hm1, hmx⟩ := mem_Icc.mp hm
      have he := ht _ hp _ (Nat.div_pos hmx hm1) (Nat.div_le_self X m)
      calc
        _ ≤ (↑(chainPrimes (d * j + 1) (X / m)).card : ℝ) * (w (X / m) * w m) :=
          mul_le_mul_of_nonneg_left (div_weight hw hm1 hmx) (Nat.cast_nonneg _)
        _ = _ := (mul_assoc _ _ _).symm
        _ ≤ F * w (d * j + 1) * w m := mul_le_mul_of_nonneg_right he (hw.nonneg _)
        _ ≤ F * w (d * j) * w m := mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (hw.anti (Nat.mul_pos hd1 hj1) (Nat.le_succ _)) hf)
          (hw.nonneg _)
        _ = _ := by rw [hw.mult hd1 hj1, mul_assoc F (w d) (w j)]
    _ = F * w d * (∑ j ∈ Icc 1 (X / d), w j) * ∑ m ∈ Icc 1 X, w m := by
      simp only [← mul_sum, ← sum_mul]
    _ ≤ F * w d * Z * Z := mul_le_mul
      (mul_le_mul_of_nonneg_left (hs _ (Nat.div_le_self X d)) (mul_nonneg hf (hw.nonneg _)))
      (hs _ le_rfl) (sum_nonneg fun i _ => hw.nonneg i)
      (mul_nonneg (mul_nonneg hf (hw.nonneg _)) hz)
    _ = _ := by ring

theorem obstruction_of_columns (hw : ChainWeight w) (hQ : 0 < Q)
    {A : Finset ℕ} {W : ℕ} {K : ℝ} (hne : A.Nonempty)
    (ha : ∀ u > Q, Nat.Prime u → u % W ∈ A) (hk : 0 < K)
    (hc : ∀ Y, 0 < Y → Y ≤ X → ∀ b ∈ A, K * chainColumn A Y W b w ≤ K - 1)
    (hz : 0 ≤ Z) (hs : ∀ Y ≤ X, ∑ j ∈ Icc 1 Y, w j ≤ Z) :
    (obstructionCount Q X : ℝ) * w X ≤
      (1 + (A.card : ℝ) * K * Z ^ 2) * ∑ d ∈ seedSet Q X, w d := by
  classical
  refine obstruction_weight_bound hw hQ (mul_nonneg (Nat.cast_nonneg _) hk.le) hz hs ?_
  intro p hp Y hy hyx
  rw [mul_assoc]
  apply chain_card_of_columns w hw.nonneg _ _ hne _ hk (hc Y hy hyx)
  · intro m u hm hu
    rw [← hw.mult hm hu]
    exact hw.anti (Nat.mul_pos hm hu) (Nat.le_succ _)
  · intro t ht
    unfold chainPrimes at ht
    have h := (mem_filter.mp ht).2.bounds
    exact ha _ (hp.trans_le h.2.1) h.2.2
  · intro t ht
    unfold chainPrimes at ht
    obtain ⟨hl, hu⟩ := mem_Icc.mp (mem_filter.mp ht).1
    exact hw.anti hl hu

end CarmichaelLab
