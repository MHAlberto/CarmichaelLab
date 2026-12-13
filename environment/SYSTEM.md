# System Environment Audit

Audit date: 2026-12-13  
Host workspace: `c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab`

## 1. Operating System & Hardware

| Component | Detected Value |
|---|---|
| OS | Microsoft Windows 10 Pro 10.0.19045 (64-bit) |
| Architecture | x86_64 (`AMD64`) |
| CPU | Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz |
| Cores / Logical CPUs | 6 physical cores / 6 logical processors |
| Total RAM | 15.93 GB |
| Free RAM (at audit) | 3.19 GB |
| Disk `C:` Total | 446.45 GB |
| Disk `C:` Free | 109.31 GB |

## 2. Pre-existing Tools & Compilers

| Category | Tool | Status (Pre-setup) | Path / Details |
|---|---|---|---|
| VCS | `git` | Found (reused) | `C:\Program Files\Git\cmd\git.exe` (`2.54.0.windows.1`) |
| GitHub CLI | `gh` | Found (reused) | `C:\Program Files\GitHub CLI\gh.exe` |
| Python | `python` / `python3` | Found (reused) | `C:\Users\Mario\AppData\Local\Python\bin\python.exe` (`3.14.3`), `pip 26.2.1` |
| Python (secondary) | `py` launcher | Found | Python 3.14-64 (default), CPython 3.11.17 |
| Package manager | `winget` | Found | `C:\Users\Mario\AppData\Local\Microsoft\WindowsApps\winget.exe` |
| Package manager | `uv` | Missing | Installed in user space for reproducible Python env |
| C/C++ Compiler | `gcc` / `g++` | Found (reused) | `C:\Strawberry\c\bin\gcc.exe` (MinGW-W64 13.2.0) |
| MSVC | Visual Studio 2022 Community | Found (reused) | `C:\Program Files\Microsoft Visual Studio\2022\Community` |
| Build tools | `cmake`, `ninja` | Found (reused) | `C:\Strawberry\c\bin\` (`make` missing on Windows; PowerShell & Makefile provided) |
| Arbitrary precision | `GMP` (`libgmp.a`, `gmp.h`) | Found | `C:\Strawberry\c\lib\libgmp.a`, `C:\Strawberry\c\include\gmp.h` |
| Rust | `rustup`, `rustc`, `cargo` | Missing | Installed via official `rustup` in user space (`~/.cargo/bin`) |
| Lean 4 | `elan`, `lean`, `lake` | Missing | Installed via official `elan` in user space (`~/.elan/bin`) |
| LaTeX | `pdflatex`, `xelatex`, `lualatex`, `bibtex`, `biber`, `latexmk` | Found (reused) | MiKTeX 25.12 (`C:\Users\Mario\AppData\Local\Programs\MiKTeX\miktex\bin\x64\`) |
| Typst | `typst` | Found (reused) | `0.15.1` (WinGet) |
| PDF extraction | `pdftotext` | Found (reused) | MiKTeX (`pdftotext.exe`); `PyMuPDF` (`fitz`) installed in Python venv |
| CAS | `SageMath` | Missing | Not natively available on Windows; WSL 2 Debian available if Linux install is desired later |
| CAS | `PARI/GP` | Missing | Standalone Windows `gp` checked/configured in user space without privileged changes |
| Linux subsystem | `WSL 2` | Found | `Debian` (Running, WSL 2), `docker-desktop` (Stopped) |

## 3. Policy Compliance

- Reused all compatible pre-existing installations (Git, Python, Visual Studio 2022, MiKTeX, Typst, `pdftotext`, GCC/GMP).
- No global system configurations were modified, no personal files were deleted, and no privileged (Administrator) system changes were performed.
- All newly installed toolchains (`uv`, `rustup`/Rust, `elan`/Lean 4, Python `.venv`, optional standalone PARI/GP) reside strictly in user-space or inside `CarmichaelLab/`.
