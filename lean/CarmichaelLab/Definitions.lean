import Mathlib.Data.Nat.Totient

namespace CarmichaelLab

/-- A positive integer `n` has a totient partner if there exists `m > 0`, `m ≠ n`,
with `Nat.totient m = Nat.totient n`. -/
def HasTotientPartner (n : ℕ) : Prop :=
  ∃ m : ℕ, 0 < m ∧ m ≠ n ∧ Nat.totient m = Nat.totient n

/-- A positive integer `n` is a counterexample to Carmichael's conjecture if
every positive integer `m` with `Nat.totient m = Nat.totient n` equals `n`. -/
def IsCarmichaelCounterexample (n : ℕ) : Prop :=
  0 < n ∧ ∀ m : ℕ, 0 < m → Nat.totient m = Nat.totient n → m = n

/-- Pomerance's sufficient condition (1974): for every prime `p`,
`(p - 1) ∣ φ(n)` implies `p ^ 2 ∣ n`. -/
def SatisfiesPomeranceCondition (n : ℕ) : Prop :=
  0 < n ∧ ∀ p : ℕ, p.Prime → (p - 1) ∣ Nat.totient n → p ^ 2 ∣ n

end CarmichaelLab
