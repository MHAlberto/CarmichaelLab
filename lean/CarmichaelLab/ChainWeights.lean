import CarmichaelLab.ChainCover
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CarmichaelLab

open Finset

noncomputable def chainClass (p Y W b : ℕ) : Finset ℕ :=
  (chainPrimes p Y).filter fun t => t % W = b

def chainSteps (Y W a b : ℕ) : Finset ℕ :=
  (Icc 1 Y).filter fun m => (m * a + 1) % W = b

noncomputable def chainColumn (A : Finset ℕ) (Y W b : ℕ) (w : ℕ → ℝ) : ℝ :=
  ∑ a ∈ A, ∑ m ∈ chainSteps Y W a b, w m

variable {p Y W b : ℕ} {A : Finset ℕ}

theorem chain_class_parent (ha : ∀ u ∈ chainPrimes p Y, u % W ∈ A)
    {t : ℕ} (ht : t ∈ chainClass p Y W b) :
    p = t ∨ ∃ a ∈ A, ∃ m ∈ chainSteps Y W a b, ∃ u ∈ chainClass p Y W a,
      m * u + 1 = t := by
  classical
  obtain ⟨ht', hb⟩ := mem_filter.mp ht
  unfold chainPrimes at ht'
  obtain ⟨hi, path⟩ := mem_filter.mp ht'
  cases path with
  | start => exact Or.inl rfl
  | @next u t path hp hd =>
    have hu := path.bounds.2.2.pos
    have hle := (Nat.sub_le t 1).trans (mem_Icc.mp hi).2
    have hl := Nat.le_of_dvd (Nat.sub_pos_of_lt hp.one_lt) hd
    have hs : u ∈ chainPrimes p Y := by
      unfold chainPrimes
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hu, hl.trans hle⟩, path⟩
    have he : (t - 1) / u * u + 1 = t := by
      rw [Nat.div_mul_cancel hd, Nat.sub_add_cancel hp.pos]
    refine Or.inr ⟨u % W, ha u hs, (t - 1) / u, ?_, u, mem_filter.mpr ⟨hs, rfl⟩, he⟩
    refine mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos hl hu,
      (Nat.div_le_self _ _).trans hle⟩, ?_⟩
    rw [← Nat.mod_add_mod, Nat.mul_mod_mod, Nat.mod_add_mod, he, hb]

private def atom (n t : ℕ) (v : ℝ) : ℝ := if n = t then v else 0

private lemma atom_nonneg (n t : ℕ) {v : ℝ} (hv : 0 ≤ v) : 0 ≤ atom n t v :=
  by unfold atom; split <;> simp [hv]

private lemma atom_sum (s : Finset ℕ) (n : ℕ) {v : ℝ} (hv : 0 ≤ v) :
    ∑ t ∈ s, atom n t v ≤ v := by
  unfold atom
  rw [sum_ite_eq]
  split <;> simp [hv]

/-- Inequality (9) with no disjointness hypothesis on incoming paths. -/
theorem chain_class_mass (w : ℕ → ℝ) (hw : ∀ n, 0 ≤ w n)
    (hm : ∀ m u, 0 < m → 0 < u → w (m * u + 1) ≤ w m * w u)
    (ha : ∀ u ∈ chainPrimes p Y, u % W ∈ A) (b : ℕ) :
    ∑ t ∈ chainClass p Y W b, w t ≤ w p +
      ∑ a ∈ A, (∑ m ∈ chainSteps Y W a b, w m) * ∑ u ∈ chainClass p Y W a, w u := by
  classical
  let F := fun t m u => atom (m * u + 1) t (w m * w u)
  have hf (t m u) : 0 ≤ F t m u := atom_nonneg _ _ (mul_nonneg (hw m) (hw u))
  have h (t) (ht : t ∈ chainClass p Y W b) :
      w t ≤ atom p t (w p) + ∑ a ∈ A, ∑ m ∈ chainSteps Y W a b,
        ∑ u ∈ chainClass p Y W a, F t m u := by
    rcases chain_class_parent ha ht with rfl | ⟨a, ha', m, hm', u, hu, he⟩
    · apply le_add_of_le_of_nonneg (by simp [atom])
      exact sum_nonneg fun _ _ => sum_nonneg fun m _ => sum_nonneg fun u _ => hf _ m u
    apply le_add_of_nonneg_of_le (atom_nonneg _ _ (hw _))
    refine le_trans ?_ (single_le_sum (fun _ _ =>
      sum_nonneg fun m _ => sum_nonneg fun u _ => hf _ m u) ha')
    refine le_trans ?_ (single_le_sum (fun m _ => sum_nonneg fun u _ => hf _ m u) hm')
    refine le_trans ?_ (single_le_sum (fun u _ => hf _ m u) hu)
    have hp : 0 < u := (mem_Icc.mp (mem_filter.mp (mem_filter.mp hu).1).1).1
    subst t
    simpa [F, atom] using hm m u (mem_Icc.mp (mem_filter.mp hm').1).1 hp
  refine (sum_le_sum h).trans ?_
  rw [sum_add_distrib, sum_comm (s := chainClass p Y W b) (t := A)]
  refine add_le_add (atom_sum _ _ (hw p)) (sum_le_sum fun a _ => ?_)
  rw [sum_comm, sum_mul]
  apply sum_le_sum
  intro m _
  rw [sum_comm, mul_sum]
  exact sum_le_sum fun u _ => atom_sum _ _ (mul_nonneg (hw m) (hw u))

/-- The column bound controls the actual endpoint count, including the root. -/
theorem chain_card_of_columns (w : ℕ → ℝ) (hw : ∀ n, 0 ≤ w n)
    (hm : ∀ m u, 0 < m → 0 < u → w (m * u + 1) ≤ w m * w u)
    (ha : ∀ u ∈ chainPrimes p Y, u % W ∈ A) (hne : A.Nonempty)
    (hmin : ∀ t ∈ chainPrimes p Y, w Y ≤ w t)
    {K : ℝ} (hk : 0 < K)
    (hc : ∀ b ∈ A, K * chainColumn A Y W b w ≤ K - 1) :
    (chainPrimes p Y).card * w Y ≤ (A.card : ℝ) * (K * w p) := by
  let H := fun a => ∑ u ∈ chainClass p Y W a, w u
  obtain ⟨b, hb, hmax⟩ := exists_max_image A H hne
  have h0 : 0 ≤ H b := sum_nonneg fun u _ => hw u
  have h1 : H b ≤ w p + chainColumn A Y W b w * H b := by
    refine (chain_class_mass w hw hm ha b).trans ?_
    unfold chainColumn
    rw [sum_mul]
    exact add_le_add le_rfl (sum_le_sum fun a h =>
      mul_le_mul_of_nonneg_left (hmax a h) (sum_nonneg fun m _ => hw m))
  have h2 : H b ≤ K * w p := by
    linarith only [mul_le_mul_of_nonneg_left h1 hk.le,
      mul_le_mul_of_nonneg_right (hc b hb) h0]
  have he : ∑ a ∈ A, H a = ∑ t ∈ chainPrimes p Y, w t :=
    sum_fiberwise_of_maps_to ha w
  have h3 := sum_le_sum hmin
  rw [sum_const, nsmul_eq_mul, ← he] at h3
  have h4 := sum_le_sum (fun a h => (hmax a h).trans h2)
  rw [sum_const, nsmul_eq_mul] at h4
  exact h3.trans h4

/-- The last algebraic step of the column estimate, without division. -/
theorem chain_column_gap {D M : ℝ} (hd : 1 ≤ D)
    (h : (4 * D + 4) * M ≤ 4 * D + 1) : 4 * D * M ≤ 4 * D - 1 := by
  apply le_of_mul_le_mul_left _ (show 0 < 4 * D + 4 by linarith)
  linarith only [mul_le_mul_of_nonneg_left h (show 0 ≤ 4 * D by linarith), hd]

end CarmichaelLab
