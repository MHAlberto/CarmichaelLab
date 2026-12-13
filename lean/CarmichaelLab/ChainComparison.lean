import CarmichaelLab.ShortScale
import Mathlib.Tactic.Ring

namespace CarmichaelLab

/-- LEM-029. Integer comparison of the two estimates, including the endpoint. -/
theorem chain_cost_comparison {Q X U N C : ℕ} (hq : 0 < Q) (hx : 0 < X)
    (hc : (2 * C) ^ 12 ≤ Q) (hu : U ^ 12 * Q ^ 5 ≤ C ^ 12 * X ^ 12)
    (hn : X ^ 3 ≤ N ^ 3 * Q) : 2 * U ≤ N ∧ U < N := by
  have h : (2 * U) ^ 12 * Q ^ 5 ≤ N ^ 12 * Q ^ 5 := by
    calc
      _ = 2 ^ 12 * (U ^ 12 * Q ^ 5) := by ring
      _ ≤ 2 ^ 12 * (C ^ 12 * X ^ 12) := Nat.mul_le_mul_left _ hu
      _ = (2 * C) ^ 12 * (X ^ 3) ^ 4 := by ring
      _ ≤ Q * (N ^ 3 * Q) ^ 4 := Nat.mul_le_mul hc (Nat.pow_le_pow_left hn 4)
      _ = _ := by ring
  have hle : 2 * U ≤ N :=
    (Nat.pow_le_pow_iff_left (by decide : 12 ≠ 0)).mp
      (Nat.le_of_mul_le_mul_right h (Nat.pow_pos hq))
  have hn0 : N ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by decide : 3 ≠ 0), zero_mul] at hn
    exact (Nat.not_le_of_lt (Nat.pow_pos hx)) hn
  exact ⟨hle, by omega⟩

theorem wins_of_chain_cost {q a X C : ℕ} (hq : 0 < q) (hx : 0 < X)
    (hc : (2 * C) ^ 12 ≤ q ^ a)
    (hu : (obstructionCount (q ^ a) X + X / q ^ (a - 1) + (a - 2)) ^ 12 *
      (q ^ a) ^ 5 ≤ C ^ 12 * X ^ 12)
    (hn : X ^ 3 ≤ progressionCount q X ^ 3 * q ^ a) : WinsAt q a X :=
  (chain_cost_comparison (Nat.pow_pos hq) hx hc hu hn).2

end CarmichaelLab
