# CarmichaelLab — Lean 4 & Mathlib Formalization Environment

- **Toolchain**: `leanprover/lean4:v4.36.0` (pinned in `lean-toolchain`)
- **Mathlib**: `leanprover-community/mathlib4` @ `v4.36.0` (precompiled `.olean` cache fetched via `lake exe cache get`)

## Module Structure

| Module | Contents |
|---|---|
| `CarmichaelLab/Definitions.lean` | `HasTotientPartner`, `IsCarmichaelCounterexample`, `SatisfiesPomeranceCondition` |
| `CarmichaelLab/Totient.lean` | Core `Nat.totient` identities (`totient_two_mul_of_odd`, `totient_two_mul_of_even`, multiplicativity, prime powers) |
| `CarmichaelLab/PrimeFactorization.lean` | `radical`, prime factor helpers |
| `CarmichaelLab/Valuations.lean` | `pVal` ($p$-adic valuation via `Nat.factorization`) |
| `CarmichaelLab/ArithmeticIdentities.lean` | Constructive partner lemmas for odd $n$ and $2 \parallel n$ |
| `CarmichaelLab/KnownResults.lean` | Proven known theorem: `four_dvd_of_counterexample` ($4 \mid n$ for any counterexample) |
| `CarmichaelLab/Conjecture.lean` | Exact formal statement `def CarmichaelConjecture : Prop` |

## Common CLI Commands (run inside `lean/`)

Ensure `~/.elan/bin` is on `PATH`:
```powershell
$env:PATH = "$env:USERPROFILE\.elan\bin;$env:PATH"
```

- **Build full project**: `lake build`
- **Check single file**: `lake env lean CarmichaelLab/Conjecture.lean`
- **Audit axioms of a theorem**:
  ```powershell
  lake env lean --stdin <<< "import CarmichaelLab.KnownResults`n#print axioms CarmichaelLab.four_dvd_of_counterexample"
  ```
- **Detect incomplete proofs (`sorry` / `admit`)**:
  ```powershell
  Select-String -Path CarmichaelLab\*.lean -Pattern '\b(sorry|admit|axiom)\b'
  ```
- **Search Mathlib theorems**: use `#check`, `exact?`, `apply?`, or grep `.lake/packages/mathlib/Mathlib/Data/Nat/Totient.lean`.

## Verification Policy

- No candidate proof may depend on `sorry`, `admit`, `sorryAx`, or custom axioms.
- Standard Lean/Mathlib axioms (`propext`, `Classical.choice`, `Quot.sound`) must be distinguished from any mathematical hypotheses.

## External Formalizations Cataloged

1. **`leanprover-community/mathlib4`** (Apache-2.0): Provides `Nat.totient`, `Nat.Prime`, `Nat.Coprime`, `Nat.factorization`, and `ArithmeticFunction.carmichael` (Carmichael's $\lambda$ function, *not* Carmichael's totient conjecture).
2. **`google-deepmind/formal-conjectures`** (Apache-2.0): Contains statement-only formalization `FormalConjectures/Wikipedia/CarmichaelTotient.lean` (open benchmark statement, not a proof).
