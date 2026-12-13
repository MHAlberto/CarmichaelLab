import Mathlib.Data.Nat.Totient
import Mathlib.Tactic.Ring
import CarmichaelLab.Definitions
import CarmichaelLab.ArithmeticIdentities

namespace CarmichaelLab

/-- Classical elementary result (Carmichael 1907 / 1922, LEM-002):
Every counterexample to Carmichael's conjecture is divisible by 4. -/
theorem four_dvd_of_counterexample {n : ℕ} (h : IsCarmichaelCounterexample n) :
    4 ∣ n := by
  rcases h with ⟨hn, huniq⟩
  have h2 : 2 ∣ n := by
    by_contra hnot2
    have hodd : Odd n := Nat.odd_iff.mpr (by omega)
    rcases odd_has_partner hn hodd with ⟨m, hmpos, hmne, hphi⟩
    exact hmne (huniq m hmpos hphi)
  rcases h2 with ⟨k, rfl⟩
  have hkpos : 0 < k := by omega
  have h2k : 2 ∣ k := by
    by_contra hnot2k
    have hodd : Odd k := Nat.odd_iff.mpr (by omega)
    rcases two_exact_has_partner hkpos hodd rfl with ⟨m, hmpos, hmne, hphi⟩
    exact hmne (huniq m hmpos hphi)
  rcases h2k with ⟨j, rfl⟩
  exact ⟨j, by ring⟩

end CarmichaelLab
