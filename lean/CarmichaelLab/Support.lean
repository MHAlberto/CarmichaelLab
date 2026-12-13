import CarmichaelLab.Definitions
import Mathlib.Data.Nat.Squarefree

namespace CarmichaelLab

/-- The radical and the remaining factor in Euler's product formula. -/
def rad (n : ℕ) := ∏ p ∈ n.primeFactors, p
def tailFactor (n : ℕ) := n / rad n
def predProduct (s : Finset ℕ) := ∏ p ∈ s, (p - 1)

variable {m n p a b : ℕ}

theorem rad_pos (n : ℕ) : 0 < rad n :=
  Finset.prod_pos fun _ h => Nat.pos_of_mem_primeFactors h

theorem rad_mul_tail (n : ℕ) : rad n * tailFactor n = n :=
  Nat.mul_div_cancel' (Nat.prod_primeFactors_dvd n)

theorem tail_dvd (n : ℕ) : tailFactor n ∣ n :=
  Nat.div_dvd_of_dvd (Nat.prod_primeFactors_dvd n)

theorem tail_pos (hn : 0 < n) : 0 < tailFactor n :=
  Nat.div_pos (Nat.le_of_dvd hn (Nat.prod_primeFactors_dvd n)) (rad_pos n)

theorem prime_dvd_tail_iff (hp : p.Prime) (hn : 0 < n) :
    p ∣ tailFactor n ↔ p ^ 2 ∣ n := by
  have hrad : p ∣ n → p ∣ rad n := fun hd =>
    Finset.dvd_prod_of_mem (fun x => x) (Nat.mem_primeFactors.mpr ⟨hp, hd, hn.ne'⟩)
  rw [sq]
  constructor
  · intro h
    exact (mul_dvd_mul (hrad (h.trans (tail_dvd n))) h).trans (rad_mul_tail n).dvd
  · intro h
    obtain ⟨k, hk⟩ := hrad ((Nat.dvd_mul_right p p).trans h)
    have hn' := rad_mul_tail n
    rw [hk, mul_assoc] at hn'
    have ht := Nat.dvd_of_mul_dvd_mul_left hp.pos (h.trans hn'.symm.dvd)
    rcases hp.dvd_mul.mp ht with hpk | hpt
    · have hs : Squarefree (rad n) := Nat.squarefree_prod_primeFactors n
      exact (Nat.squarefree_iff_prime_squarefree.mp hs p hp
        (hk.symm ▸ mul_dvd_mul_left p hpk : p * p ∣ rad n)).elim
    · exact hpt

theorem phi_expr (n : ℕ) : n.totient = tailFactor n * predProduct n.primeFactors :=
  Nat.totient_eq_div_primeFactors_mul n

theorem pred_pos (n : ℕ) : 0 < predProduct n.primeFactors :=
  Finset.prod_pos fun _ h => Nat.sub_pos_of_lt (Nat.prime_of_mem_primeFactors h).one_lt

theorem scale_phi (h : (a * b).primeFactors = b.primeFactors) :
    (a * b).totient = a * b.totient := by
  apply Nat.mul_right_cancel (rad_pos b)
  unfold rad
  have he := Nat.totient_mul_prod_primeFactors (a * b)
  rw [h] at he
  rw [he, mul_assoc a b.totient, Nat.totient_mul_prod_primeFactors, mul_assoc]

/-- LEM-005. Cancellation of the common support. -/
theorem tail_balance (hs : m.primeFactors ⊆ n.primeFactors)
    (he : m.totient = n.totient) :
    tailFactor m = tailFactor n * predProduct (n.primeFactors \ m.primeFactors) := by
  apply Nat.mul_right_cancel (pred_pos m)
  rw [← phi_expr, he, phi_expr n, mul_assoc]
  exact congrArg (tailFactor n * ·) (Finset.prod_sdiff hs).symm

theorem eq_of_same_support (hs : m.primeFactors = n.primeFactors)
    (he : m.totient = n.totient) : m = n := by
  rw [phi_expr, phi_expr, hs] at he
  have ht := Nat.mul_right_cancel (pred_pos n) he
  have hr : rad m = rad n := by unfold rad; rw [hs]
  exact (rad_mul_tail m).symm.trans (by rw [ht, hr, rad_mul_tail])

/-- Each lost prime occurs once and all primes of its predecessor survive. -/
theorem lost_prime (hm : 0 < m) (hs : m.primeFactors ⊆ n.primeFactors)
    (he : m.totient = n.totient) (hp : p ∈ n.primeFactors) (hx : p ∉ m.primeFactors) :
    ¬ p ^ 2 ∣ n ∧ (p - 1).primeFactors ⊆ m.primeFactors := by
  have ht := tail_balance hs he
  have hdiv : tailFactor n * predProduct (n.primeFactors \ m.primeFactors) ∣ m :=
    ht ▸ tail_dvd m
  obtain ⟨hpr, _, hn⟩ := Nat.mem_primeFactors.mp hp
  constructor
  · intro h
    have hd := (prime_dvd_tail_iff hpr (Nat.pos_of_ne_zero hn)).mpr h
    exact hx (Nat.mem_primeFactors.mpr ⟨hpr,
      (dvd_mul_of_dvd_left hd _).trans hdiv, hm.ne'⟩)
  · have hd : p - 1 ∣ predProduct (n.primeFactors \ m.primeFactors) :=
      Finset.dvd_prod_of_mem (fun x => x - 1) (Finset.mem_sdiff.mpr ⟨hp, hx⟩)
    exact Nat.primeFactors_mono ((dvd_mul_of_dvd_right hd _).trans hdiv) hm.ne'

theorem drop_prime (hn : 0 < n) (hp : p ∈ n.primeFactors) (hx : ¬ p ^ 2 ∣ n)
    (hs : (p - 1).primeFactors ⊆ n.primeFactors) :
    ∃ m : ℕ, 0 < m ∧ m.primeFactors ⊂ n.primeFactors ∧ m.totient = n.totient := by
  obtain ⟨hpr, ⟨k, rfl⟩, _⟩ := Nat.mem_primeFactors.mp hp
  have hk : k ≠ 0 := right_ne_zero_of_mul hn.ne'
  have hp' : 0 < p - 1 := Nat.sub_pos_of_lt hpr.one_lt
  have hpk : ¬ p ∣ k := fun h => hx (by rw [sq]; exact mul_dvd_mul_left p h)
  have hnot : p ∉ k.primeFactors := fun h => hpk (Nat.dvd_of_mem_primeFactors h)
  have hsub : (p - 1).primeFactors ⊆ k.primeFactors := by
    rw [Nat.primeFactors_mul hpr.ne_zero hk, hpr.primeFactors] at hs
    intro q hq
    rcases Finset.mem_union.mp (hs hq) with h | h
    · obtain rfl := Finset.mem_singleton.mp h
      have := Nat.le_of_dvd hp' (Nat.dvd_of_mem_primeFactors hq)
      omega
    · exact h
  have hsp : ((p - 1) * k).primeFactors = k.primeFactors := by
    rw [Nat.primeFactors_mul hp'.ne' hk, Finset.union_eq_right.mpr hsub]
  refine ⟨(p - 1) * k, Nat.mul_pos hp' (Nat.pos_of_ne_zero hk), ?_, ?_⟩
  · rw [hsp]
    exact ⟨Nat.primeFactors_mono (Nat.dvd_mul_left k p) hn.ne', fun h => hnot (h hp)⟩
  · rw [scale_phi hsp, Nat.totient_mul_of_prime_of_not_dvd hpr hpk]

theorem descent_iff (hn : 0 < n) :
    (∃ m : ℕ, 0 < m ∧ m.primeFactors ⊂ n.primeFactors ∧ m.totient = n.totient) ↔
    ∃ p ∈ n.primeFactors, ¬ p ^ 2 ∣ n ∧ (p - 1).primeFactors ⊆ n.primeFactors := by
  constructor
  · rintro ⟨m, hm, hs, he⟩
    obtain ⟨p, hp, hx⟩ := Finset.exists_of_ssubset hs
    obtain ⟨h1, h2⟩ := lost_prime hm hs.1 he hp hx
    exact ⟨p, hp, h1, h2.trans hs.1⟩
  · rintro ⟨p, hp, hx, hs⟩
    exact drop_prime hn hp hx hs

end CarmichaelLab
