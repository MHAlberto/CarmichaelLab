# PARI/GP Integration

PARI/GP (`gp64.exe` 2.19.1) is installed as a standalone user-space binary at:
`environment/tools/pari/gp64.exe` (excluded from Git via `.gitignore`, re-downloadable via `environment/setup.sh` / `scripts/lab.ps1`).

## Running from Terminal

```powershell
.\environment\tools\pari\gp64.exe -q -f pari\examples.gp
```

## Invoking from Python

```python
from carmichaellab.bridges import call_pari_gp
print(call_pari_gp("eulerphi(360)"))
print(call_pari_gp("factor(10^12 + 39)"))
```

Use PARI/GP for fast ECM/MPQS factorization, APR-CL primality proving (`isprime`), algebraic number theory, and symbolic arithmetic before reimplementing specialized algorithms.
