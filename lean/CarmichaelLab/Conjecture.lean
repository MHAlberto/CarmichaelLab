import Mathlib.Data.Nat.Totient

/-- Carmichael's Totient Function Conjecture (1907 / 1922):
For every positive integer `n`, there exists a positive integer `m ≠ n`
such that `Nat.totient m = Nat.totient n`.

Formalized strictly as a `Prop` (NOT an axiom and NOT a proved theorem). -/
def CarmichaelConjecture : Prop :=
  ∀ n : ℕ, 0 < n →
    ∃ m : ℕ,
      0 < m ∧
      m ≠ n ∧
      Nat.totient m = Nat.totient n
