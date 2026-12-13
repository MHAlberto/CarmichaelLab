import CarmichaelLab.Support

namespace CarmichaelLab

variable {m n p : ℕ}

/-- LEM-006. Exact criterion for adding just one prime and losing none. -/
theorem insertion_iff (hn : 0 < n) (hp : p.Prime) (hx : ¬ p ∣ n) :
    (∃ m : ℕ, 0 < m ∧ m.primeFactors = insert p n.primeFactors ∧
      m.totient = n.totient) ↔ p - 1 ∣ tailFactor n := by
  have hnot : p ∉ n.primeFactors := fun h => hx (Nat.dvd_of_mem_primeFactors h)
  constructor
  · rintro ⟨m, _, hs, he⟩
    rw [phi_expr, phi_expr, hs] at he
    unfold predProduct at he
    rw [Finset.prod_insert hnot, ← mul_assoc] at he
    exact (Nat.mul_right_cancel (pred_pos n) he) ▸ Nat.dvd_mul_left (p - 1) (tailFactor m)
  · rintro ⟨c, hc⟩
    let b := rad n * c
    have he : (p - 1) * b = n := by
      unfold b
      rw [mul_left_comm, ← hc, rad_mul_tail]
    have hb : 0 < b := Nat.pos_of_ne_zero (right_ne_zero_of_mul (he.trans_ne hn.ne'))
    have hd : b ∣ n := he ▸ Nat.dvd_mul_left b (p - 1)
    have hs : b.primeFactors = n.primeFactors := by
      refine Finset.Subset.antisymm (Nat.primeFactors_mono hd hn.ne') ?_
      exact (Nat.prod_primeFactors_dvd_iff hb.ne').mp (Nat.dvd_mul_right (rad n) c)
    have hsc : ((p - 1) * b).primeFactors = b.primeFactors := by rw [he, hs]
    refine ⟨p * b, Nat.mul_pos hp.pos hb, ?_, ?_⟩
    · rw [Nat.primeFactors_mul hp.ne_zero hb.ne', hp.primeFactors, hs]
      simp
    · rw [Nat.totient_mul_of_prime_of_not_dvd hp (fun h => hx (h.trans hd)),
        ← scale_phi hsc, he]

theorem forced_square (h : IsCarmichaelCounterexample n) (hp : p.Prime)
    (hd : p - 1 ∣ tailFactor n) : p ^ 2 ∣ n := by
  obtain ⟨hn, hu⟩ := h
  by_cases hpn : p ∣ n
  · by_contra hx
    have hm := Nat.mem_primeFactors.mpr ⟨hp, hpn, hn.ne'⟩
    obtain ⟨m, hm', hs, he⟩ := drop_prime hn hm hx
      (Nat.primeFactors_mono (hd.trans (tail_dvd n)) hn.ne')
    exact hs.ne (congrArg Nat.primeFactors (hu m hm' he))
  · obtain ⟨m, hm, hs, he⟩ := (insertion_iff hn hp hpn).mpr hd
    rw [hu m hm he] at hs
    have hmem : p ∈ n.primeFactors := hs.symm ▸ Finset.mem_insert_self p n.primeFactors
    exact (hpn (Nat.dvd_of_mem_primeFactors hmem)).elim

theorem pred_dvd_phi (hp : p.Prime) (h : p ∣ n) : p - 1 ∣ n.totient :=
  (Nat.totient_prime hp) ▸ Nat.totient_dvd_of_dvd h

theorem pom_square (h : SatisfiesPomeranceCondition n) (hp : p ∈ n.primeFactors) :
    p ^ 2 ∣ n :=
  h.2 p (Nat.prime_of_mem_primeFactors hp)
    (pred_dvd_phi (Nat.prime_of_mem_primeFactors hp) (Nat.dvd_of_mem_primeFactors hp))

/-- LEM-007 (THM-003). A proof using cancellation of the common support. -/
theorem pom_unique (h : SatisfiesPomeranceCondition n) : IsCarmichaelCounterexample n := by
  refine ⟨h.1, ?_⟩
  intro m hm he
  have hs : m.primeFactors ⊆ n.primeFactors := by
    intro q hq
    obtain ⟨hp, hd, _⟩ := Nat.mem_primeFactors.mp hq
    have ht := pred_dvd_phi hp hd
    rw [he] at ht
    exact Nat.mem_primeFactors.mpr ⟨hp, (dvd_pow_self q (by decide : 2 ≠ 0)).trans (h.2 q hp ht), h.1.ne'⟩
  apply eq_of_same_support _ he
  refine Finset.Subset.antisymm hs ?_
  intro q hq
  by_contra hx
  exact (lost_prime hm hs he hq hx).1 (pom_square h hq)

theorem rad_sq_dvd_of_pom (h : SatisfiesPomeranceCondition n) : rad n ^ 2 ∣ n := by
  rw [sq, ← Nat.dvd_div_iff_mul_dvd (show rad n ∣ n from Nat.prod_primeFactors_dvd n)]
  apply (Nat.prod_primeFactors_dvd_iff (tail_pos h.1).ne').mpr
  intro q hq
  have hp := Nat.prime_of_mem_primeFactors hq
  exact Nat.mem_primeFactors.mpr ⟨hp, (prime_dvd_tail_iff hp h.1).mpr (pom_square h hq),
    (tail_pos h.1).ne'⟩

/-- LEM-008. The full barrier can be tested on squares of squarefree numbers. -/
theorem pom_iff_closed_square :
    (∃ n, SatisfiesPomeranceCondition n) ↔
    ∃ a : ℕ, 0 < a ∧ Squarefree a ∧ ∀ p : ℕ, p.Prime → p - 1 ∣ (a ^ 2).totient → p ∣ a := by
  constructor
  · rintro ⟨n, h⟩
    refine ⟨rad n, rad_pos n, Nat.squarefree_prod_primeFactors n, ?_⟩
    intro p hp hd
    have ht := hd.trans (Nat.totient_dvd_of_dvd (rad_sq_dvd_of_pom h))
    have hm := Nat.mem_primeFactors.mpr ⟨hp, (dvd_pow_self p (by decide : 2 ≠ 0)).trans (h.2 p hp ht), h.1.ne'⟩
    exact Finset.dvd_prod_of_mem (fun x => x) hm
  · rintro ⟨a, ha, _, hc⟩
    exact ⟨a ^ 2, pow_pos ha 2, fun p hp hd => pow_dvd_pow_of_dvd (hc p hp hd) 2⟩

theorem closed_rad_of_counterexample (h : IsCarmichaelCounterexample n) :
    ∃ a : ℕ, 0 < a ∧ Squarefree a ∧ ∀ p : ℕ, p.Prime → p - 1 ∣ a → p ∣ a := by
  refine ⟨rad (tailFactor n), rad_pos _, Nat.squarefree_prod_primeFactors _, ?_⟩
  intro p hp hd
  have ht := forced_square h hp (hd.trans (Nat.prod_primeFactors_dvd _))
  have hm := Nat.mem_primeFactors.mpr
    ⟨hp, (prime_dvd_tail_iff hp h.1).mpr ht, (tail_pos h.1).ne'⟩
  exact Finset.dvd_prod_of_mem (fun x => x) hm

end CarmichaelLab
