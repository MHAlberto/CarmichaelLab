# TOOLS.md — Tool Execution & Interoperability Guide

All commands assume working directory `c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab`.

## 1. Unified Task Runner (Windows PowerShell & Makefile)

```powershell
.\scripts\lab.ps1 doctor        # Check all installed tools and versions
.\scripts\lab.ps1 test-python   # Run pytest + hypothesis suite
.\scripts\lab.ps1 test-rust     # Build and run Rust unit/integration tests
.\scripts\lab.ps1 build-lean    # Build Lean 4 + Mathlib project & check sorry
.\scripts\lab.ps1 test-pari     # Run PARI/GP examples
.\scripts\lab.ps1 build-paper   # Compile paper/main.tex -> paper/main.pdf
.\scripts\lab.ps1 bench-rust    # Run Rust criterion benchmarks
.\scripts\lab.ps1 search "Pomerance"  # Search local corpus
.\scripts\lab.ps1 verify-all    # Run full laboratory verification
```

A POSIX-compatible `Makefile` with identical targets is also provided at the repository root.

## 2. Local Corpus Search (Minimize Context Tokens)

```powershell
& "$env:USERPROFILE\.local\bin\uv.exe" run --project python clab-search --list-papers
& "$env:USERPROFILE\.local\bin\uv.exe" run --project python clab-search "Pomerance" --scope knowledge --max-hits 5
& "$env:USERPROFILE\.local\bin\uv.exe" run --project python clab-search "totient" --scope text --max-hits 5
```

## 3. Python ↔ Rust JSON CLI Bridge

```python
from carmichaellab.bridges import call_rust_cli
print(call_rust_cli("totient", {"n": 360}))
print(call_rust_cli("factored-totient", {"factors": {"2": 100000, "3": 50000}}))
print(call_rust_cli("primality", {"n": "170141183460469231731687303715884105727"}))
```

## 4. Python ↔ PARI/GP Bridge

```python
from carmichaellab.bridges import call_pari_gp
print(call_pari_gp("eulerphi(360)"))
print(call_pari_gp("isprime(2^61 - 1)"))
```

## 5. Python ↔ Lean 4 Bridge

```python
from carmichaellab.bridges import check_lean_file
res = check_lean_file("CarmichaelLab/Conjecture.lean")
assert res["ok"]
```

## 6. Direct Lean 4 Axiom Audit

```powershell
$env:PATH = "$env:USERPROFILE\.elan\bin;$env:PATH"
Set-Location lean
"import CarmichaelLab.KnownResults`n#print axioms CarmichaelLab.four_dvd_of_counterexample" | lake env lean --stdin
```
