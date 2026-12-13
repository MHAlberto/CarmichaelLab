# ENVIRONMENT_REPORT.md — CarmichaelLab Delivery Report

**Status**: **READY FOR ASTRA**  
**Prepared**: 2026-12-13  
**Repository Root**: `c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab`

## 1. Tools Reused vs. Installed

- **Reused (no global modifications)**:
  - `git 2.54.0.windows.1`, `gh`, `python 3.14.3`
  - Visual Studio 2022 Community (MSVC linker for Rust)
  - GCC/G++ `13.2.0` (MinGW-W64) + `libgmp.a` / `gmp.h`
  - MiKTeX `25.12` (`pdflatex`, `xelatex`, `lualatex`, `bibtex`, `biber`, `latexmk`, `pdftotext`)
  - Typst `0.15.1`
- **Installed strictly in user space (zero privileged changes)**:
  - `uv 0.13.15` (`~/.local/bin/uv.exe`) + isolated `CPython 3.12.16` virtual environment in `python/.venv` (117 packages including `sympy 1.14.0`, `gmpy2 2.3.2`, `numpy 2.5.5`, `scipy 1.18.1`, `pandas 3.1.2`, `matplotlib 3.11.2`, `mpmath 1.3.0`, `networkx 3.7`, `joblib 1.6.0`, `pymupdf 2.2`, `jupyterlab 4.6.7`, `pytest 9.2.0`, `hypothesis 6.173.2`).
  - `rustup` + `rustc 1.100.1` + `cargo 1.100.1` (`~/.cargo/bin`).
  - `elan 4.5.0` + `Lean 4.36.0` + `Mathlib v4.36.0` with 9,117 precompiled `.olean` cache files (`~/.elan/bin`).
  - Standalone `PARI/GP 2.19.1` (`environment/tools/pari/gp64.exe`, GMP-6.1.2 kernel).

See `environment/VERSIONS.md` and `environment/SYSTEM.md` for full details.

## 2. Verification & Test Results

| Subsystem | Verification Command | Result |
|---|---|---|
| Python + Property Tests + Bridges | `uv run pytest -v` | **11/11 passed** (cross-checked against SymPy, Rust CLI, and PARI/GP) |
| Corpus Search CLI | `uv run clab-search "Pomerance"` | **Passed** (returns compact snippets with file/line refs) |
| Rust Suite + Release CLI | `cargo test` & `cargo build --release` | **4/4 passed**, 0 warnings, release binary `carmichaellab-cli.exe` built |
| Lean 4 + Mathlib | `lake build` | **Succeeded (18,266 jobs)**; `CarmichaelConjecture` formalized as `Prop`; `four_dvd_of_counterexample` proved with zero `sorry`/`admit`/custom axioms |
| PARI/GP 2.19.1 | `gp64.exe -q -f pari/examples.gp` | **Passed** (exact factorization, `eulerphi`, `isprime`, totient preimages) |
| LaTeX Manuscript Template | `pdflatex` + `bibtex` + `pdflatex` ×2 | **Compiled cleanly** (`paper/main.pdf`, 3 pages, 273 KB, BibTeX integrated) |

## 3. Bibliographic Corpus Summary

- **Total papers indexed**: **18** (`literature/index.json`, `literature/references.bib`, 18 structured notes in `literature/notes/`).
- **Open-access PDFs downloaded & SHA-256 verified (11)**:
  - `1958_erdos_some_remarks_on_eulers_phi_function.pdf` (IMPAN OA; scanned PDF without embedded text layer)
  - `1998_ford_distribution_of_totients.pdf` (`arXiv:1104.3264`, 193 KB text extracted)
  - `1999_ford_number_of_solutions_of_phi_x_eq_m.pdf` (`arXiv:math/9907204`, 91 KB text extracted)
  - `2007_smarandache_on_carmichaels_conjecture.pdf` (`arXiv:0704.2453`, unrefereed, 10 KB text)
  - `2010_ford_luca_pomerance_common_values_phi_sigma.pdf` (`arXiv:0906.3380`, 43 KB text)
  - `2011_luca_pollack_arithmetic_function_carmichaels_conjecture.pdf` (JTNB OA, 54 KB text)
  - `2019_chen_hao_diophantine_equations_eulers_totient.pdf` (`arXiv:1711.00180`, 106 KB text)
  - `2019_eyyunni_sparse_subsets_and_eulers_totient.pdf` (`arXiv:1907.09847`, 68 KB text)
  - `2024_eulers_totient_polynomials_finite_fields.pdf` (`arXiv:2401.17727`, 55 KB text)
  - `2025_shannon_shiue_he_special_cases_carmichaels_conjecture.pdf` (NNTDM OA, 79 KB text)
  - `2026_he_family_Xqps_carmichaels_totient_conjecture.pdf` (`arXiv:2610.34808`, unrefereed, 44 KB text)
- **Not automatically downloaded (access controls respected; DOIs, URLs, and full notes recorded)**:
  - AMS open-archive papers (`carmichael1907`, `carmichael1922`, `klee1947`, `pomerance1974`, `schlafly_wagon1994`) — `www.ams.org` returns HTTP 403 to CLI clients; freely viewable via interactive browser using the recorded AMS URLs.
  - `klee1969` (paywalled via Taylor & Francis / JSTOR) and `masai_vallette1982` (Boll. UMI institutional archive).

## 4. Knowledge Base & Formalizations

- **Knowledge Base (`knowledge/`)**: 8 definitions (`DEF-001`..`008`), 10 theorems (`THM-001`..`010`), 4 core lemmas (`LEM-001`..`004`), 5 equivalences (`EQV-001`..`005`), 6 techniques (`TEC-001`..`006`), and 5 open problems (`OP-001`..`005`), indexed in `KNOWLEDGE_INDEX.md`.
- **External Formalizations Cataloged**:
  - `leanprover-community/mathlib4` (Apache-2.0): `Nat.totient`, prime factorization, `ArithmeticFunction.carmichael` ($\lambda(n)$, not the conjecture).
  - `google-deepmind/formal-conjectures` (Apache-2.0): `FormalConjectures/Wikipedia/CarmichaelTotient.lean` (statement only, unproven).

## 5. Computational Capacity & Detected Limitations

- **Hardware**: Intel Core i5-9400 (6 cores / 6 threads @ 2.90 GHz), 15.93 GB RAM, 109 GB free disk.
- **Limitations**:
  1. **SageMath** is not installed natively on Windows (no native Windows build); WSL 2 Debian is available if the user wishes to install `sagemath` via `sudo apt install sagemath`. PARI/GP 2.19.1 + SymPy + `gmpy2` cover all immediate number-theoretic CAS needs.
  2. **`rug` crate in Rust** is omitted on native Windows MSVC because `gmp-mpfr-sys` requires MSYS2 autotools; `num-bigint` + symbolic `FactoredInt` + `rayon` provide native exact arbitrary-precision arithmetic in Rust, while GMP is available via Python `gmpy2` and PARI/GP.
  3. **Memory guidance for Lean 4**: On a 16 GB host, prefer targeted Mathlib imports (e.g., `Mathlib.Data.Nat.Totient`) in new Lean helper modules rather than monolithic `import Mathlib` to avoid parallel memory paging.
  4. **`erdos1958` PDF** is a scanned image without an embedded text layer; `tesseract` OCR is not installed on the host.

## 6. Main Commands

```powershell
.\scripts\lab.ps1 doctor        # Environment health check
.\scripts\lab.ps1 test-python   # Python + bridge test suite
.\scripts\lab.ps1 test-rust     # Rust tests + release build
.\scripts\lab.ps1 build-lean    # Lean 4 build + sorry check
.\scripts\lab.ps1 test-pari     # PARI/GP verification
.\scripts\lab.ps1 build-paper   # Compile paper/main.pdf
.\scripts\lab.ps1 search "term" # Search local corpus
.\scripts\lab.ps1 verify-all    # Full verification suite
```

## 7. Pending Work (For Astra)

No mathematical proof attempt has been performed. Astra is ready to begin Phase 1 via `ASTRA_START.md` and `AGENTS.md`.
