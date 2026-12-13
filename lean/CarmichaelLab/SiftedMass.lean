import CarmichaelLab.SieveBlocks
import CarmichaelLab.ChainCount

namespace CarmichaelLab

open Finset

/-- Positive integers up to qX+1 in the target class with no small prime divisor. -/
def SiftedClass (S : Finset ℕ) (q X z : ℕ) : Prop :=
  ∀ n ∈ S, 0 < n ∧ n ≤ q * X + 1 ∧ q ∣ n - 1 ∧
    ∀ p : ℕ, p.Prime → p ∣ n → z < p

def middlePrimes (x z : ℕ) : Finset ℕ :=
  (Icc 1 x).filter fun p => Nat.Prime p ∧ z < p ∧ p ^ 2 ≤ x

variable {S : Finset ℕ} {q X z : ℕ}

theorem SiftedClass.composite_divisor (h : SiftedClass S q X z)
    {n : ℕ} (hn : n ∈ S) (hne : n ≠ 1) (hc : ¬ n.Prime) :
    ∃ p ∈ middlePrimes (q * X + 1) z, p ∣ n := by
  obtain ⟨hp, hle, _, hs⟩ := h n hn
  have ht := Nat.minFac_prime hne
  have hd := Nat.minFac_dvd n
  exact ⟨n.minFac, mem_filter.mpr
    ⟨mem_Icc.mpr ⟨ht.pos, (Nat.le_of_dvd hp hd).trans hle⟩, ht, hs _ ht hd,
      (Nat.minFac_sq_le_self hp hc).trans hle⟩, hd⟩

theorem SiftedClass.prime_card (h : SiftedClass S q X z) (hq : 0 < q) :
    (S.filter Nat.Prime).card ≤ progressionCount q X := by
  have rep : ∀ n ∈ S, q * ((n - 1) / q) + 1 = n := by
    intro n hn
    obtain ⟨hp, _, hd, _⟩ := h n hn
    rw [Nat.mul_div_cancel' hd, Nat.sub_add_cancel hp]
  apply card_le_card_of_injOn (fun n => (n - 1) / q)
  · intro n hn
    obtain ⟨hs, hp⟩ := mem_filter.mp hn
    obtain ⟨hn', hl, hd, _⟩ := h n hs
    have hh := rep n hs
    have hle : (n - 1) / q ≤ X := by
      apply Nat.le_of_mul_le_mul_left _ hq
      omega
    exact mem_filter.mpr ⟨mem_Icc.mpr
      ⟨Nat.div_pos (Nat.le_of_dvd (Nat.sub_pos_of_lt hp.one_lt) hd) hq, hle⟩, by rw [hh]; exact hp⟩
  · intro m hm n hn he
    exact (rep m (mem_filter.mp hm).1).symm.trans
      ((congrArg (fun k => q * k + 1) he).trans (rep n (mem_filter.mp hn).1))

def divisorMass (S P : Finset ℕ) (f : ℕ → ℝ) : ℝ :=
  ∑ p ∈ P, ∑ n ∈ S, if p ∣ n then f n else 0

/-- LEM-025. Every composite has a middle prime divisor. Multiple counting
is harmless because the weights are nonnegative. -/
theorem SiftedClass.mass_cover (h : SiftedClass S q X z) (hq : 0 < q)
    (f : ℕ → ℝ) (hf : ∀ n, 0 ≤ f n) (hp : ∀ p ∈ S, Nat.Prime p → f p ≤ 2) :
    ∑ n ∈ S, f n ≤ f 1 + 2 * (progressionCount q X : ℝ) +
      divisorMass S (middlePrimes (q * X + 1) z) f := by
  let P := middlePrimes (q * X + 1) z
  have hpos (n p : ℕ) : 0 ≤ if p ∣ n then f n else 0 := by
    split
    · exact hf n
    · exact le_rfl
  have hlocal (n : ℕ) (hn : n ∈ S) :
      f n ≤ (if n = 1 then f 1 else 0) + (if n.Prime then (2 : ℝ) else 0) +
        ∑ p ∈ P, if p ∣ n then f n else 0 := by
    have hnn := sum_nonneg (s := P) (fun p _ => hpos n p)
    by_cases he : n = 1
    · subst n
      simp only [ite_true, ite_eq_right Nat.not_prime_one, add_zero]
      exact le_add_of_nonneg_right hnn
    rw [ite_eq_right he, zero_add]
    by_cases hpr : Nat.Prime n
    · rw [ite_eq_left hpr]
      exact (hp n hn hpr).trans (le_add_of_nonneg_right hnn)
    rw [ite_eq_right hpr, zero_add]
    obtain ⟨p, hpm, hd⟩ := h.composite_divisor hn he hpr
    have hsingle := single_le_sum (s := P) (fun t _ => hpos n t) (a := p) hpm
    rwa [ite_eq_left hd] at hsingle
  have hsum := sum_le_sum hlocal
  rw [sum_add_distrib, sum_add_distrib, sum_comm (s := S) (t := P)] at hsum
  refine hsum.trans (add_le_add (add_le_add ?_ ?_) le_rfl)
  · rw [sum_ite_eq']
    split
    · exact le_rfl
    · exact hf 1
  · rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast h.prime_card hq) (by norm_num)

theorem prime_lower_of_sifted_mass (h : SiftedClass S q X z) (hq : 0 < q)
    (f : ℕ → ℝ) (hf : ∀ n, 0 ≤ f n) (hp : ∀ p ∈ S, Nat.Prime p → f p ≤ 2)
    (M : ℝ) (hmain : M / 2 ≤ ∑ n ∈ S, f n)
    (herr : f 1 + divisorMass S (middlePrimes (q * X + 1) z) f ≤ M / 4) :
    M ≤ 8 * (progressionCount q X : ℝ) := by
  linarith only [hmain, herr, h.mass_cover hq f hf hp]

theorem chain_test_of_sifted_mass (h : SiftedClass S q X z) (hq : 0 < q)
    (f : ℕ → ℝ) (hf : ∀ n, 0 ≤ f n) (hp : ∀ p ∈ S, Nat.Prime p → f p ≤ 2)
    (M : ℝ) (hmain : M / 2 ≤ ∑ n ∈ S, f n)
    (herr : f 1 + divisorMass S (middlePrimes (q * X + 1) z) f ≤ M / 4)
    (a : ℕ) (hthreshold :
      8 * ((obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) : ℕ) : ℝ) < M) :
    obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2) < progressionCount q X := by
  have ht := hthreshold.trans_le (prime_lower_of_sifted_mass h hq f hf hp M hmain herr)
  have hl := lt_of_mul_lt_mul_left ht (by norm_num : (0 : ℝ) ≤ 8)
  exact_mod_cast hl

end CarmichaelLab
