# Bibliographic Search Log

Date: 2026-12-13  
Target: Carmichael's Totient Function Conjecture ($\forall n > 0,\ \exists m \neq n,\ \varphi(m) = \varphi(n)$).

## 1. Sources & APIs Queried

- **arXiv API** (`export.arxiv.org/api/query`) & arXiv PDF archive
- **OpenAlex API** (`api.openalex.org/works`)
- **American Mathematical Society (AMS)** journal metadata (Bulletin AMS, Proceedings AMS, Mathematics of Computation)
- **EuDML / IMPAN** (Acta Arithmetica open archive)
- **Centre Mersenne / Numdam** (Journal de Théorie des Nombres de Bordeaux)
- **Notes on Number Theory and Discrete Mathematics (NNTDM)** open archive
- **Web search** across Semantic Scholar, Project Euclid, Mathlib4, and `google-deepmind/formal-conjectures`

## 2. Queries Executed

- `"Carmichael" "On Euler's" 1907 1922 Bull AMS DOI pdf`
- `"On a conjecture of Carmichael" Klee 1947 "On Carmichael's conjecture" Pomerance 1974 AMS DOI pdf`
- `"Carmichael's totient" OR "Carmichael's conjecture" site:arxiv.org`
- `"Carmichael's totient" OR "CarmichaelConjecture" "Lean" OR "Mathlib" github`
- `"Schlafly" "Wagon" "Carmichael's conjecture" 1994 Math Comp DOI "Masai" "Vallette" 1982`
- `"Erdos" 1958 "Some remarks on Euler's" Acta Arithmetica pdf "Kevin Ford" "distribution of totients" "number of solutions" arXiv`
- `"formal-conjectures" "Carmichael" totient github lean`
- OpenAlex queries: `Carmichael totient conjecture`, `On a conjecture of Carmichael Klee`, `On Carmichael's conjecture Pomerance`, `Some remarks on Euler phi function Erdos 1958`
- arXiv query: `all:"Carmichael" AND all:"totient" AND all:"conjecture"`

## 3. Download Summary & Access Limitations

- **Downloaded & SHA-256 verified (11 PDFs)**:
  - `1958_erdos_some_remarks_on_eulers_phi_function.pdf` (IMPAN open access; scanned image PDF without embedded OCR text layer — `pdftotext` yields 5 bytes; visual inspection or OCR needed if reading full scan).
  - `1998_ford_distribution_of_totients.pdf` (`arXiv:1104.3264`; full text extracted: 193 KB).
  - `1999_ford_number_of_solutions_of_phi_x_eq_m.pdf` (`arXiv:math/9907204`; full text extracted: 91 KB).
  - `2007_smarandache_on_carmichaels_conjecture.pdf` (`arXiv:0704.2453`; unrefereed preprint; full text extracted: 10 KB).
  - `2010_ford_luca_pomerance_common_values_phi_sigma.pdf` (`arXiv:0906.3380`; full text extracted: 43 KB).
  - `2011_luca_pollack_arithmetic_function_carmichaels_conjecture.pdf` (Centre Mersenne open access; full text extracted: 54 KB).
  - `2019_chen_hao_diophantine_equations_eulers_totient.pdf` (`arXiv:1711.00180`; full text extracted: 106 KB).
  - `2019_eyyunni_sparse_subsets_and_eulers_totient.pdf` (`arXiv:1907.09847`; full text extracted: 68 KB).
  - `2024_eulers_totient_polynomials_finite_fields.pdf` (`arXiv:2401.17727`; full text extracted: 55 KB).
  - `2025_shannon_shiue_he_special_cases_carmichaels_conjecture.pdf` (NNTDM open access; full text extracted: 79 KB).
  - `2026_he_family_Xqps_carmichaels_totient_conjecture.pdf` (`arXiv:2610.34808`; unrefereed preprint; full text extracted: 44 KB).
- **Accessible via browser / institutional portal only (not automatically downloaded — HTTP 403 or paywall respected)**:
  - `carmichael1907`, `carmichael1922`, `klee1947`, `pomerance1974`, `schlafly_wagon1994`: Open-access on `www.ams.org` via interactive browser, but `www.ams.org` returns HTTP 403 to automated HTTP clients. Legitimate browser URLs and DOIs are recorded in `references.bib` and `index.json`.
  - `klee1969`: Paywalled via Taylor & Francis / JSTOR (`10.1080/00029890.1969.12000260`).
  - `masai_vallette1982`: Print/archive in *Boll. Un. Mat. Ital.* (available via institutional library / EuDML Italian archive).

## 4. Formalization Survey (Lean 4)

- **Mathlib4** (`leanprover-community/mathlib4`, Apache-2.0): Contains `Nat.totient` (`Mathlib.Data.Nat.Totient`), prime factorization (`Nat.factorization`), and `ArithmeticFunction.carmichael` (which is $\lambda(n)$, NOT Carmichael's totient conjecture). Does **not** contain a proof of Carmichael's totient conjecture.
- **Formal Conjectures** (`google-deepmind/formal-conjectures`, Apache-2.0): Contains statement-only formalization `FormalConjectures/Wikipedia/CarmichaelTotient.lean` (open conjecture, `sorry`-marked benchmark statement, not a proof).
