import Mathlib.Data.Nat.Totient
import CarmichaelLab.Totient

namespace CarmichaelLab

/-- For any positive odd `n`, `2 * n ≠ n` and `φ(2 * n) = φ(n)`. -/
theorem odd_has_partner {n : ℕ} (hn : 0 < n) (hodd : Odd n) :
    ∃ m : ℕ, 0 < m ∧ m ≠ n ∧ Nat.totient m = Nat.totient n := by
  refine ⟨2 * n, by omega, by omega, totient_two_mul_of_odd hodd⟩

/-- If `n = 2 * k` with `k` odd and positive, then `k ≠ n` and `φ(k) = φ(n)`. -/
theorem two_exact_has_partner {n k : ℕ} (hk : 0 < k) (hodd : Odd k) (hn : n = 2 * k) :
    ∃ m : ℕ, 0 < m ∧ m ≠ n ∧ Nat.totient m = Nat.totient n := by
  refine ⟨k, hk, by omega, ?_⟩
  rw [hn, totient_two_mul_of_odd hodd]

end CarmichaelLab
