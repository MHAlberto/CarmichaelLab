import CarmichaelLab.Weighted

namespace CarmichaelLab

/-- Closure common to the totient under Pomerance and the tail under uniqueness. -/
def PredClosed (b : ℕ) : Prop := ∀ p : ℕ, p.Prime → p - 1 ∣ b → p ∣ b

/-- A large repeated prime power, either present or reached via predecessors. -/
inductive ChainObstruction (Q : ℕ) : ℕ → Prop
  | power {k r e : ℕ} (hr : r.Prime) (he : 2 ≤ e) (hl : Q ≤ r ^ e) (hd : r ^ e ∣ k) :
      ChainObstruction Q k
  | step {k t : ℕ} (ht : t.Prime) (hd : t ∣ k) (prev : ChainObstruction Q (t - 1)) :
      ChainObstruction Q k

variable {b k Q n q a : ℕ}

theorem predClosed_of_pom (h : SatisfiesPomeranceCondition n) : PredClosed n.totient := by
  intro p hp hd
  rw [phi_expr]
  exact dvd_mul_of_dvd_left (pom_tail_dvd h hp hd) _

theorem predClosed_of_unique (h : IsCarmichaelCounterexample n) :
    PredClosed (tailFactor n) :=
  fun _ hp hd => (prime_dvd_tail_iff hp h.1).mpr (forced_square h hp hd)

/-- LEM-017. Descend strictly until a missing power has exponent at least two. -/
theorem obstruction_of_not_dvd (hc : PredClosed b) (hf : FirstNondivisor b Q)
    (hk : 0 < k) (hx : ¬ k ∣ b) : ChainObstruction Q k := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    rw [Nat.dvd_iff_prime_pow_dvd_dvd] at hx
    push Not at hx
    obtain ⟨r, e, hr, hd, hn⟩ := hx
    have hl : Q ≤ r ^ e := le_of_not_gt fun h => hn (hf.2.2 _ (pow_pos hr.pos _) h)
    by_cases he : 2 ≤ e
    · exact .power hr he hl hd
    have hcases : e = 0 ∨ e = 1 := by omega
    rcases hcases with rfl | rfl
    · exact (hn (by simp)).elim
    rw [pow_one] at hd hn
    have hlt := Nat.le_of_dvd hk hd
    have hp := hr.one_lt
    exact .step hr hd (ih (r - 1) (by omega) (by omega) fun h => hn (hc r hr h))

theorem ChainObstruction.le (h : ChainObstruction Q k) (hk : 0 < k) : Q ≤ k := by
  induction h with
  | power _ _ hl hd => exact hl.trans (Nat.le_of_dvd hk hd)
  | step ht hd _ ih =>
    exact (ih (Nat.sub_pos_of_lt ht.one_lt)).trans
      ((Nat.sub_le _ _).trans (Nat.le_of_dvd hk hd))

theorem SmallPrimePowers.no_obstruction (h : SmallPrimePowers Q k) :
    ¬ ChainObstruction Q k := by
  intro ho
  cases ho with
  | power hp _ hl hd => exact (Nat.not_lt_of_ge hl) (h.2 _ _ hp hd)
  | step ht hd prev =>
    have hl := prev.le (Nat.sub_pos_of_lt ht.one_lt)
    have hx := h.2 _ 1 ht (by simpa using hd)
    rw [pow_one] at hx
    omega

theorem two_factor_no_obstruction {u v : ℕ} (hu : 0 < u) (hv : 0 < v)
    (hul : u < Q) (hvl : v < Q) (hc : u.Coprime v) : ¬ ChainObstruction Q (u * v) := by
  apply SmallPrimePowers.no_obstruction
  refine ⟨Nat.mul_pos hu hv, ?_⟩
  intro r e hr hd
  by_cases hx : r ∣ u
  · have hy : ¬ r ∣ v := fun h => hr.not_dvd_one (by
      have hg := Nat.dvd_gcd hx h
      rwa [hc.gcd_eq_one] at hg)
    have hru := ((hr.coprime_iff_not_dvd.mpr hy).pow_left e).dvd_of_dvd_mul_right hd
    exact lt_of_le_of_lt (Nat.le_of_dvd hu hru) hul
  · have hrv := ((hr.coprime_iff_not_dvd.mpr hx).pow_left e).dvd_of_dvd_mul_left hd
    exact lt_of_le_of_lt (Nat.le_of_dvd hv hrv) hvl

/-- LEM-018. The two exceptional sets need not be disjoint. -/
theorem progression_obstruction (hc : PredClosed b) (hf : FirstNondivisor b (q ^ a))
    (hq : q.Prime) (ha : 2 ≤ a) (hk : 0 < k) (hx : ¬ q * k ∣ b) :
    ChainObstruction (q ^ a) k ∨ q ^ (a - 1) ∣ k := by
  by_cases hd : k ∣ b
  · right
    rw [Nat.dvd_iff_prime_pow_dvd_dvd] at hx
    push Not at hx
    obtain ⟨r, e, hr, hm, hn⟩ := hx
    by_cases he : r = q
    · subst r
      have hl : a ≤ e := le_of_not_gt fun h =>
        hn (hf.2.2 _ (pow_pos hq.pos _) (Nat.pow_lt_pow_right hq.one_lt h))
      have ht := (pow_dvd_pow q hl).trans hm
      apply Nat.dvd_of_mul_dvd_mul_left hq.pos
      rwa [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ a)]
    · have hcop := ((Nat.coprime_primes hr hq).mpr he).pow_left e
      exact (hn ((hcop.dvd_of_dvd_mul_left hm).trans hd)).elim
  · exact Or.inl (obstruction_of_not_dvd hc hf hk hd)

end CarmichaelLab
