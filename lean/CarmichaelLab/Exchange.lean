import CarmichaelLab.Closure

namespace CarmichaelLab

variable {n m d : ℕ} {s : Finset ℕ}

private theorem cancel_common (n u : ℕ) (s : Finset ℕ) :
    u * predProduct s = n.totient ↔
    u * predProduct (s \ n.primeFactors) =
      tailFactor n * predProduct (n.primeFactors \ s) := by
  have hc : 0 < predProduct (s ∩ n.primeFactors) :=
    Finset.prod_pos fun _ h =>
      Nat.sub_pos_of_lt (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp h).2).one_lt
  have ha : predProduct (s \ n.primeFactors) * predProduct (s ∩ n.primeFactors) =
      predProduct s := by
    rw [← Finset.sdiff_inter_self_left s n.primeFactors]
    exact Finset.prod_sdiff Finset.inter_subset_left
  have hb : predProduct (n.primeFactors \ s) * predProduct (s ∩ n.primeFactors) =
      predProduct n.primeFactors := by
    rw [← Finset.sdiff_inter_self_right n.primeFactors s]
    exact Finset.prod_sdiff Finset.inter_subset_right
  rw [phi_expr, ← ha, ← hb, ← mul_assoc, ← mul_assoc]
  exact ⟨Nat.mul_right_cancel hc, fun h => congrArg (· * _) h⟩

/-- LEM-009. Exact feasibility criterion for any prescribed prime support. -/
theorem support_exchange_iff (n : ℕ) (hs : ∀ p ∈ s, Nat.Prime p) :
    (∃ m : ℕ, 0 < m ∧ m.primeFactors = s ∧ m.totient = n.totient) ↔
    ∃ u : ℕ, 0 < u ∧ u.primeFactors ⊆ s ∧
      u * predProduct (s \ n.primeFactors) = tailFactor n * predProduct (n.primeFactors \ s) := by
  constructor
  · rintro ⟨m, hm, rfl, he⟩
    refine ⟨tailFactor m, tail_pos hm, Nat.primeFactors_mono (tail_dvd m) hm.ne', ?_⟩
    exact (cancel_common n _ _).mp ((phi_expr m).symm.trans he)
  · rintro ⟨u, hu, hsub, he⟩
    have hr : 0 < ∏ p ∈ s, p := Finset.prod_pos fun p h => (hs p h).pos
    have hsp : ((∏ p ∈ s, p) * u).primeFactors = s := by
      rw [Nat.primeFactors_mul hr.ne' hu.ne', Nat.primeFactors_prod hs,
        Finset.union_eq_left.mpr hsub]
    refine ⟨_, Nat.mul_pos hr hu, hsp, ?_⟩
    rw [phi_expr, tailFactor, rad, hsp, Nat.mul_div_cancel_left u hr]
    exact (cancel_common n u s).mpr he

theorem lost_factor_dvd (he : m.totient = n.totient)
    (hd : d ∣ tailFactor n) (hc : d.Coprime m) :
    d ∣ predProduct (m.primeFactors \ n.primeFactors) := by
  have h := (cancel_common n _ _).mp ((phi_expr m).symm.trans he)
  apply (hc.of_dvd_right (tail_dvd m)).dvd_of_dvd_mul_left
  rw [h]
  exact dvd_mul_of_dvd_left hd _

theorem lost_repeated_prime {q : ℕ} (hn : 0 < n) (he : m.totient = n.totient)
    (hq : q.Prime) (hq2 : q ^ 2 ∣ n) (hx : ¬ q ∣ m) :
    q ∣ predProduct (m.primeFactors \ n.primeFactors) :=
  lost_factor_dvd he ((prime_dvd_tail_iff hq hn).mpr hq2) (hq.coprime_iff_not_dvd.mpr hx)

end CarmichaelLab
