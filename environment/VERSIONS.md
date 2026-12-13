# Exact Tool & Library Versions

Recorded: 2026-12-13

## Core System & Toolchains

| Component | Exact Version | Origin |
|---|---|---|
| OS | Microsoft Windows 10 Pro 10.0.19045 (x86_64) | Host |
| Git | `2.54.0.windows.1` | Reused |
| Python (system) | `3.14.3` | Reused |
| Python (project `.venv`) | `CPython 3.12.16` | Installed via `uv` |
| `uv` | `0.13.15` (`4beab0863 2026-12-12`) | Installed (user space) |
| Rust (`rustc`) | `1.100.1` (`20ddd0171 2026-11-25`) | Installed via `rustup` (user space) |
| Cargo | `1.100.1` (`3acc79c0c 2026-11-05`) | Installed via `rustup` (user space) |
| Elan | `4.5.0` (`36ddaff58 2026-11-30`) | Installed (user space) |
| Lean 4 | `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) | Installed via `elan` (user space) |
| Mathlib4 | `v4.36.0` (`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) | Precompiled cache (9,117 files) |
| PARI/GP | `2.19.1` (amd64 mingw, GMP-6.1.2 kernel) | Standalone user-space binary |
| SageMath | Not installed (see `sage/README.md`) | — |
| GCC / G++ | `13.2.0` (MinGW-W64 Strawberry) | Reused |
| MSVC | Visual Studio 2022 Community | Reused |
| MiKTeX (`pdflatex`) | `MiKTeX-pdfTeX 4.23 (MiKTeX 25.12)` | Reused |
| BibTeX | `0.99e (MiKTeX 25.12)` | Reused |
| Typst | `0.15.1` (`9dfd3a08`) | Reused |

## Key Python Packages (`python/.venv`)

- `sympy==1.14.0`
- `numpy==2.5.5`
- `scipy==1.18.1`
- `pandas==3.1.2`
- `matplotlib==3.11.2`
- `mpmath==1.3.0`
- `gmpy2==2.3.2`
- `networkx==3.7`
- `joblib==1.6.0`
- `pymupdf==2.2`
- `jupyterlab==4.6.7`
- `pytest==9.2.0`
- `hypothesis==6.173.2`
- `carmichaellab==0.1.0` (local editable/workspace package)

## Key Rust Crates (`rust/Cargo.lock`)

- `num-bigint 0.4.8`
- `num-integer 0.1.47`
- `num-traits 0.2.19`
- `rayon 1.12.0`
- `serde 1.0.230`
- `serde_json 1.0.157`
- `criterion 0.5.1`
