"""Build literature/index.json and structured notes in literature/notes/."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab")
PDF_DIR = ROOT / "literature" / "pdf"
TEXT_DIR = ROOT / "literature" / "text"
NOTES_DIR = ROOT / "literature" / "notes"
NOTES_DIR.mkdir(parents=True, exist_ok=True)

PAPERS = [
    {
        "id": "carmichael1907",
        "title": "On Euler's phi-function",
        "authors": ["R. D. Carmichael"],
        "year": 1907,
        "venue": "Bulletin of the American Mathematical Society 13(5), 241-243",
        "doi": "10.1090/S0002-9904-1907-01453-2",
        "url": "https://www.ams.org/journals/bull/1907-13-05/S0002-9904-1907-01453-2/",
        "publication_status": "peer-reviewed (contains retracted proof)",
        "access_status": "ams-browser-open-access (HTTP 403 to CLI)",
        "pdf": None,
        "text": None,
        "summary": "First paper claiming that phi(x)=n never has a unique solution. The proof contained an unstated gap (assuming a specific prime divisor structure without justification), later retracted in Carmichael (1922).",
        "definitions": ["Totient equation phi(x)=n", "Multiplicity of preimages"],
        "theorems": ["Claimed theorem: phi(x)=n never has a unique solution (flawed proof; retracted 1922)."],
        "lemmas": ["Parity and factor-2 arguments for odd n (phi(2n)=phi(n))."],
        "techniques": ["Elementary prime-factor swapping"],
        "hypotheses": ["None (unconditional claim, flawed)."],
        "partial_results": ["Correctly handles odd n and n with 2 || n via phi(n)=phi(2n)."],
        "obstacles": ["Fails when 4 | n and every simple prime-replacement creates a prime already dividing n."],
        "open_problems": ["Carmichael's totient conjecture itself."],
        "cross_references": ["carmichael1922", "klee1947"],
        "pages": "pp. 241-243",
        "relevance": "Historical origin of the conjecture and cautionary example of subtle flaws in naive prime-replacement arguments."
    },
    {
        "id": "carmichael1922",
        "title": "Note on Euler's phi-function",
        "authors": ["R. D. Carmichael"],
        "year": 1922,
        "venue": "Bulletin of the American Mathematical Society 28(3), 109-110",
        "doi": "10.1090/S0002-9904-1922-03504-5",
        "url": "https://www.ams.org/journals/bull/1922-28-03/S0002-9904-1922-03504-5/",
        "publication_status": "peer-reviewed",
        "access_status": "ams-browser-open-access (HTTP 403 to CLI)",
        "pdf": None,
        "text": None,
        "summary": "Retracts the 1907 proof, states Carmichael's conjecture formally, and establishes elementary necessary conditions on any counterexample n (4|n, 9|n, etc.), proving any counterexample satisfies n > 10^37.",
        "definitions": ["Counterexample to Carmichael's conjecture: n with A(phi(n)) = 1."],
        "theorems": ["Any counterexample n satisfies 4 | n, 3^2 | n, 7^2 | n, and n > 10^37 (THM-001, THM-002)."],
        "lemmas": ["If p is prime and p-1 | phi(n) with p nmid n, then phi(p*d) = phi(n) for some divisor d when phi(d) = phi(n)/(p-1)."],
        "techniques": ["Forced prime-power divisibility via totient-preserving factorizations"],
        "hypotheses": ["Assumes existence of a counterexample n with A(phi(n)) = 1."],
        "partial_results": ["Lower bound n > 10^37."],
        "obstacles": ["Generating arbitrarily many forced primes stops unless one can guarantee infinitely many primes p with p-1 | phi(n)."],
        "open_problems": ["Whether any counterexample exists."],
        "cross_references": ["carmichael1907", "klee1947", "pomerance1974"],
        "pages": "pp. 109-110",
        "relevance": "Foundational forced-divisor framework used by all subsequent lower-bound and structural results."
    },
    {
        "id": "klee1947",
        "title": "On a conjecture of Carmichael",
        "authors": ["V. L. Klee, Jr."],
        "year": 1947,
        "venue": "Bulletin of the American Mathematical Society 53(12), 1183-1186",
        "doi": "10.1090/S0002-9904-1947-08940-0",
        "url": "https://www.ams.org/journals/bull/1947-53-12/S0002-9904-1947-08940-0/",
        "publication_status": "peer-reviewed",
        "access_status": "ams-browser-open-access (HTTP 403 to CLI)",
        "pdf": None,
        "text": None,
        "summary": "Systematically generalizes Carmichael's forced-divisor rules: if d | n and p = 1 + phi(d) is prime with p nmid n, then n cannot be a counterexample; extends the lower bound to n > 10^400.",
        "definitions": ["Totient-preserving prime-substitution criterion (Klee's criterion)."],
        "theorems": ["If n is a counterexample and d | n is a unitary-like divisor such that p = 1 + phi(d) is prime, then p | n (and under stronger conditions p^2 | n). Any counterexample satisfies n > 10^400 (THM-003)."],
        "lemmas": ["Prime-power exponent forcing: if p | n with p^a || n, conditions forcing a >= 2."],
        "techniques": ["Iterative forced-prime closure", "Divisor-totient substitution"],
        "hypotheses": ["Assumes A(phi(n)) = 1."],
        "partial_results": ["n > 10^400; 2^2, 3^2, 7^2, 43^2 | n, etc."],
        "obstacles": ["Closure terminates finitely for fixed small divisor sets without a general primality-producing theorem."],
        "open_problems": ["Whether forced-divisor closure is always infinite for any hypothetical counterexample."],
        "cross_references": ["carmichael1922", "masai_vallette1982", "schlafly_wagon1994"],
        "pages": "pp. 1183-1186",
        "relevance": "Core structural engine for deriving forced prime divisors of a minimal counterexample."
    },
    {
        "id": "erdos1958",
        "title": "Some remarks on Euler's phi function",
        "authors": ["P. Erdos"],
        "year": 1958,
        "venue": "Acta Arithmetica 4(1), 10-19",
        "doi": None,
        "url": "https://eudml.org/doc/206104",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded (scanned PDF; no embedded OCR layer)",
        "pdf": "literature/pdf/1958_erdos_some_remarks_on_eulers_phi_function.pdf",
        "text": "literature/text/1958_erdos_some_remarks_on_eulers_phi_function.txt",
        "summary": "Proves that if there exists at least one k with A(k) = c (for any fixed c >= 1), then there exist infinitely many k with A(k) = c (in fact, a positive proportion or > x^{1-eps} up to x). In particular, if Carmichael's conjecture fails once, it fails infinitely often.",
        "definitions": ["Totient multiplicity A(k) = #{m : phi(m) = k}."],
        "theorems": ["Erdos's Propagation Theorem (THM-004): If A(k_0) = c for some k_0, then A(k) = c for infinitely many k (indeed, > x^{1-eps} values k <= x)."],
        "lemmas": ["Multiplying a unique-totient integer n by a large prime p with no colliding totient factorizations preserves A(phi(n*p)) = A(phi(n))."],
        "techniques": ["Sieve methods", "Brun's sieve", "Multiplicative perturbation by large primes"],
        "hypotheses": ["Assumes existence of a single k_0 with A(k_0) = c."],
        "partial_results": ["Shows Carmichael's conjecture cannot have finitely many counterexamples."],
        "obstacles": ["Does not rule out the existence of a first counterexample k_0."],
        "open_problems": ["Erdos-Sierpinski multiplicity spectrum (resolved for c >= 2 by Ford 1999; open for c = 1)."],
        "cross_references": ["ford1998", "ford1999"],
        "pages": "pp. 10-19",
        "relevance": "Establishes that a counterexample propagates to a dense-in-log-scale family of counterexamples."
    },
    {
        "id": "klee1969",
        "title": "Is there an n for which phi(x)=n has a unique solution?",
        "authors": ["V. Klee"],
        "year": 1969,
        "venue": "The American Mathematical Monthly 76(3), 288-289",
        "doi": "10.1080/00029890.1969.12000260",
        "url": "https://doi.org/10.1080/00029890.1969.12000260",
        "publication_status": "peer-reviewed",
        "access_status": "paywalled (Taylor & Francis / JSTOR)",
        "pdf": None,
        "text": None,
        "summary": "Concise exposition of Carmichael's conjecture, summarizing Klee's 1947 criteria and posing the problem to a wider mathematical audience.",
        "definitions": ["Unique totient value."],
        "theorems": ["Survey of Carmichael (1922) and Klee (1947) necessary conditions."],
        "lemmas": [],
        "techniques": ["Expository synthesis"],
        "hypotheses": [],
        "partial_results": ["Popularized the conjecture and its forced-prime conditions."],
        "obstacles": ["Lack of general structural contradiction."],
        "open_problems": ["Carmichael's totient conjecture."],
        "cross_references": ["klee1947", "pomerance1974"],
        "pages": "pp. 288-289",
        "relevance": "Clear survey connecting Klee's 1947 results to Pomerance (1974)."
    },
    {
        "id": "pomerance1974",
        "title": "On Carmichael's conjecture",
        "authors": ["Carl Pomerance"],
        "year": 1974,
        "venue": "Proceedings of the American Mathematical Society 43(2), 297-298",
        "doi": "10.1090/S0002-9939-1974-0332760-3",
        "url": "https://www.ams.org/journals/proc/1974-043-02/S0002-9939-1974-0332760-3/",
        "publication_status": "peer-reviewed",
        "access_status": "ams-browser-open-access (HTTP 403 to CLI)",
        "pdf": None,
        "text": None,
        "summary": "Gives a remarkable sufficient condition for n to be a counterexample to Carmichael's conjecture: if for every prime p, (p-1) | phi(n) implies p^2 | n, then A(phi(n)) = 1. Also connects this to the distribution of primes in arithmetic progressions (first prime p == 1 mod d).",
        "definitions": ["Pomerance's sufficient condition for a counterexample."],
        "theorems": ["Pomerance's Criterion (THM-005): If n is a positive integer such that for every prime p with (p-1) | phi(n) we have p^2 | n, then phi(m) = phi(n) implies m = n (so n is a counterexample)."],
        "lemmas": ["Any m with phi(m) = phi(n) can only be divisible by primes p with (p-1) | phi(n); comparing 2-adic/p-adic valuations forces m = n."],
        "techniques": ["Divisibility comparison of phi(m) and phi(n)", "Linnik-type prime distribution heuristics"],
        "hypotheses": ["Condition: (p-1) | phi(n) => p^2 | n."],
        "partial_results": ["Shows that disproving the existence of such n is weaker than Carmichael's conjecture, yet already touches deep prime-distribution conjectures."],
        "obstacles": ["Even ruling out Pomerance's condition unconditionally requires controlling primes p == 1 (mod d) beyond current unconditional Linnik bounds."],
        "open_problems": ["Does any integer n satisfy Pomerance's condition?"],
        "cross_references": ["carmichael1922", "klee1947", "luca_pollack2011"],
        "pages": "pp. 297-298",
        "relevance": "Crucial barrier/benchmark theorem: any proof of Carmichael's conjecture must in particular rule out Pomerance's condition!"
    },
    {
        "id": "masai_vallette1982",
        "title": "A lower bound for a counterexample to Carmichael's conjecture",
        "authors": ["P. Masai", "A. Valette"],
        "year": 1982,
        "venue": "Bollettino della Unione Matematica Italiana (6) 1-A(2), 313-316",
        "doi": None,
        "url": None,
        "publication_status": "peer-reviewed",
        "access_status": "print/institutional-archive",
        "pdf": None,
        "text": None,
        "summary": "Extends Klee's forced-divisor method using computer-assisted prime-divisor chains to prove that any counterexample to Carmichael's conjecture satisfies n > 10^10000.",
        "definitions": ["Forced-divisor chain."],
        "theorems": ["Any counterexample satisfies n > 10^10000 (THM-006)."],
        "lemmas": ["Generalizations of Klee's 1947 divisor-totient primality tests."],
        "techniques": ["Computational forced-prime propagation"],
        "hypotheses": ["Assumes A(phi(n)) = 1."],
        "partial_results": ["Lower bound 10^10000."],
        "obstacles": ["Purely finite lower-bound method; cannot yield a proof."],
        "open_problems": ["General proof of Carmichael's conjecture."],
        "cross_references": ["klee1947", "schlafly_wagon1994"],
        "pages": "pp. 313-316",
        "relevance": "Historical milestone in computational forced-divisor analysis."
    },
    {
        "id": "schlafly_wagon1994",
        "title": "Carmichael's conjecture on the Euler function is valid below 10^{10,000,000}",
        "authors": ["Aaron Schlafly", "Stan Wagon"],
        "year": 1994,
        "venue": "Mathematics of Computation 63(207), 415-419",
        "doi": "10.1090/S0025-5718-1994-1226815-3",
        "url": "https://www.ams.org/journals/mcom/1994-63-207/S0025-5718-1994-1226815-3/",
        "publication_status": "peer-reviewed",
        "access_status": "ams-browser-open-access (HTTP 403 to CLI)",
        "pdf": None,
        "text": None,
        "summary": "Refines Klee's and Masai-Vallette's forced-divisor criteria and runs a large-scale prime search to prove any counterexample satisfies n > 10^{10,000,000}.",
        "definitions": ["Klee-Schlafly-Wagon forced prime sets."],
        "theorems": ["Any counterexample satisfies n > 10^{10,000,000} (THM-007)."],
        "lemmas": ["Improved criteria for forcing p^2 | n vs p | n."],
        "techniques": ["Forced-divisor trees", "Computational prime generation"],
        "hypotheses": ["Assumes A(phi(n)) = 1."],
        "partial_results": ["Lower bound 10^{10,000,000}."],
        "obstacles": ["Finite computational lower bound only."],
        "open_problems": ["General proof."],
        "cross_references": ["masai_vallette1982", "ford1998"],
        "pages": "pp. 415-419",
        "relevance": "Illustrates the limits of finite forced-divisor expansion (non-goal to extend)."
    },
    {
        "id": "ford1998",
        "title": "The distribution of totients",
        "authors": ["Kevin Ford"],
        "year": 1998,
        "venue": "The Ramanujan Journal 2(1-2), 67-151 (arXiv:1104.3264)",
        "doi": "10.1023/A:1009761909132",
        "url": "https://arxiv.org/abs/1104.3264",
        "publication_status": "peer-reviewed (with updated arXiv version)",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/1998_ford_distribution_of_totients.pdf",
        "text": "literature/text/1998_ford_distribution_of_totients.txt",
        "summary": "Determines the true order of magnitude of V(x) = #{m <= x : A(m) >= 1} and proves that any counterexample to Carmichael's conjecture satisfies n > 10^{10^{10}}, while also proving a strong conditional/structural relationship with A(m)=k.",
        "definitions": ["V(x) = number of totients <= x", "V_k(x) = #{m <= x : A(m) = k}", "Normal anatomy of totients."],
        "theorems": ["True order of V(x) (THM-008)", "Lower bound n > 10^{10^{10}} for any counterexample to Carmichael's conjecture (THM-009)."],
        "lemmas": ["Structure of shifted primes p-1 dividing m", "Anatomy of smooth/rough totient preimages."],
        "techniques": ["Analytic number theory", "Sieve methods", "Multiplicative anatomy of integers"],
        "hypotheses": ["Unconditional."],
        "partial_results": ["Best known lower bound n > 10^{10^{10}}; sharp understanding of V(x)."],
        "obstacles": ["Analytic methods control typical totients, not every extremal/exceptional integer."],
        "open_problems": ["Carmichael's conjecture (k=1 case of V_k(x))."],
        "cross_references": ["erdos1958", "ford1999"],
        "pages": "Ramanujan J. pp. 67-151; arXiv:1104.3264 (78 pp.)",
        "relevance": "Definitive modern analytic reference on Euler's totient value set and multiplicity."
    },
    {
        "id": "ford1999",
        "title": "The number of solutions of phi(x)=m",
        "authors": ["Kevin Ford"],
        "year": 1999,
        "venue": "Annals of Mathematics 150(1), 283-311 (arXiv:math/9907204)",
        "doi": "10.2307/121103",
        "url": "https://arxiv.org/abs/math/9907204",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/1999_ford_number_of_solutions_of_phi_x_eq_m.pdf",
        "text": "literature/text/1999_ford_number_of_solutions_of_phi_x_eq_m.txt",
        "summary": "Proves Sierpinski's conjecture unconditionally: for every integer k >= 2, there exists m such that A(m) = k (in fact, V_k(x) >> V(x) or infinitely many m). Leaves k = 1 (Carmichael's conjecture) as the sole unresolved multiplicity.",
        "definitions": ["Exact totient multiplicity A(m) = k."],
        "theorems": ["Ford's Theorem (THM-010): For every integer k >= 2, there exist infinitely many m with A(m) = k."],
        "lemmas": ["Construction of controlled preimage trees using primes with prescribed factorization of p-1."],
        "techniques": ["Linear sieve / Chen-type prime constructions", "Controlled preimage trees"],
        "hypotheses": ["Unconditional."],
        "partial_results": ["Complete resolution of Sierpinski's conjecture for all k >= 2."],
        "obstacles": ["Construction inherently produces >= 2 solutions due to the parity/2-factor symmetry phi(n) = phi(2n) for odd n."],
        "open_problems": ["Case k = 1 (Carmichael's conjecture)."],
        "cross_references": ["erdos1958", "ford1998"],
        "pages": "Ann. Math. pp. 283-311; arXiv:math/9907204 (27 pp.)",
        "relevance": "Pinpoints why k = 1 is structurally singular compared to all k >= 2."
    },
    {
        "id": "smarandache2007",
        "title": "On Carmichael's Conjecture",
        "authors": ["Florentin Smarandache"],
        "year": 2007,
        "venue": "arXiv:0704.2453",
        "doi": "10.48550/arXiv.0704.2453",
        "url": "https://arxiv.org/abs/0704.2453",
        "publication_status": "preprint (unrefereed)",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2007_smarandache_on_carmichaels_conjecture.pdf",
        "text": "literature/text/2007_smarandache_on_carmichaels_conjecture.txt",
        "summary": "Short unrefereed note reviewing elementary divisibility properties of hypothetical counterexamples to Carmichael's conjecture.",
        "definitions": ["Elementary counterexample divisibility conditions."],
        "theorems": ["Elementary restatements (verify independently; unrefereed)."],
        "lemmas": [],
        "techniques": ["Elementary divisibility"],
        "hypotheses": [],
        "partial_results": ["Elementary observations only."],
        "obstacles": ["No breakthrough beyond classical Klee criteria."],
        "open_problems": ["Carmichael's conjecture."],
        "cross_references": ["carmichael1922", "klee1947"],
        "pages": "arXiv:0704.2453",
        "relevance": "Low; included for completeness with explicit unrefereed caveat."
    },
    {
        "id": "ford_luca_pomerance2010",
        "title": "Common values of the arithmetic functions phi and sigma",
        "authors": ["Kevin Ford", "Florian Luca", "Carl Pomerance"],
        "year": 2010,
        "venue": "Bulletin of the London Mathematical Society 42(3), 478-488 (arXiv:0906.3380)",
        "doi": "10.1112/blms/bdq014",
        "url": "https://arxiv.org/abs/0906.3380",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2010_ford_luca_pomerance_common_values_phi_sigma.pdf",
        "text": "literature/text/2010_ford_luca_pomerance_common_values_phi_sigma.txt",
        "summary": "Proves there are infinitely many integers in the intersection of the ranges of phi and sigma, using tools closely tied to totient preimage anatomy.",
        "definitions": ["Common values of phi(n) and sigma(m)."],
        "theorems": ["Infinitely many n exist with n = phi(a) = sigma(b)."],
        "lemmas": ["Distribution of primes p with p-1 smooth and divisor-rich."],
        "techniques": ["Sieve methods", "Multiplicative value-set overlap"],
        "hypotheses": ["Unconditional."],
        "partial_results": ["Resolves Erdos's question on common values of phi and sigma."],
        "obstacles": [],
        "open_problems": ["Density of common values."],
        "cross_references": ["ford1998", "luca_pollack2011"],
        "pages": "arXiv:0906.3380",
        "relevance": "Modern analytic techniques for constructing controlled totient values."
    },
    {
        "id": "luca_pollack2011",
        "title": "An arithmetic function arising from Carmichael's conjecture",
        "authors": ["Florian Luca", "Paul Pollack"],
        "year": 2011,
        "venue": "Journal de Theorie des Nombres de Bordeaux 23(3), 697-714",
        "doi": "10.5802/jtnb.783",
        "url": "https://jtnb.centre-mersenne.org/item/10.5802/jtnb.783/",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2011_luca_pollack_arithmetic_function_carmichaels_conjecture.pdf",
        "text": "literature/text/2011_luca_pollack_arithmetic_function_carmichaels_conjecture.txt",
        "summary": "Studies the arithmetic function F(n) = #{p prime : (p-1) | phi(n), p nmid n} and related Pomerance-type functions arising directly from Pomerance's 1974 criterion for Carmichael's conjecture.",
        "definitions": ["Pomerance-derived prime-counting function for primes p with (p-1) | phi(n)."],
        "theorems": ["Distribution and extreme values of the arithmetic function arising from Pomerance's criterion (THM-011)."],
        "lemmas": ["Normal order and upper/lower bounds for primes p with p-1 | phi(n)."],
        "techniques": ["Analytic number theory", "Pomerance criterion analysis", "Sieve bounds"],
        "hypotheses": ["Unconditional (with some conditional remarks under GRH/Elliott-Halberstam)."],
        "partial_results": ["Shows Pomerance's condition fails for almost all n with quantitative bounds."],
        "obstacles": ["Does not eliminate all possible exceptional n."],
        "open_problems": ["Whether the function can vanish on any n > 1."],
        "cross_references": ["pomerance1974", "ford1998"],
        "pages": "JTNB pp. 697-714",
        "relevance": "Directly investigates the quantitative obstruction in Pomerance's criterion."
    },
    {
        "id": "chen_hao2019",
        "title": "Diophantine equations involving Euler's totient function",
        "authors": ["Yong-Gao Chen", "Tian Hao"],
        "year": 2019,
        "venue": "Acta Arithmetica 188, 255-267 (arXiv:1711.00180)",
        "doi": "10.4064/aa180402-12-12",
        "url": "https://arxiv.org/abs/1711.00180",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2019_chen_hao_diophantine_equations_eulers_totient.pdf",
        "text": "literature/text/2019_chen_hao_diophantine_equations_eulers_totient.txt",
        "summary": "Studies Diophantine equations of the form phi(x) = phi(y) + ... and related totient multiplicity equations.",
        "definitions": ["Totient Diophantine equations."],
        "theorems": ["Structural classification of solutions to specific totient equations."],
        "lemmas": ["2-adic and small-prime valuation constraints on totient equations."],
        "techniques": ["Elementary & analytic Diophantine analysis"],
        "hypotheses": ["Unconditional."],
        "partial_results": ["Exact solution families for restricted totient equations."],
        "obstacles": [],
        "open_problems": ["General totient Diophantine equations."],
        "cross_references": ["erdos1958", "ford1998"],
        "pages": "arXiv:1711.00180",
        "relevance": "Useful Diophantine techniques for totient equations."
    },
    {
        "id": "das_eyyunni_patil2019",
        "title": "Sparse subsets of the natural numbers and Euler's totient function",
        "authors": ["Mithun Kumar Das", "Pramod Eyyunni", "Bhuwanesh Rao Patil"],
        "year": 2019,
        "venue": "Proc. Indian Acad. Sci. Math. Sci. 129, 27 (arXiv:1907.09847)",
        "doi": "10.1007/s12044-019-0512-x",
        "url": "https://arxiv.org/abs/1907.09847",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2019_eyyunni_sparse_subsets_and_eulers_totient.pdf",
        "text": "literature/text/2019_eyyunni_sparse_subsets_and_eulers_totient.txt",
        "summary": "Investigates Banach density and sparse subsets related to phi(n), including the ratio of extremal preimages in connection with Carmichael's conjecture.",
        "definitions": ["Maximal/minimal preimage ratios for totients."],
        "theorems": ["Density results for subsets defined via totient preimage bounds."],
        "lemmas": ["Preimage ratio bounds."],
        "techniques": ["Asymptotic/Banach density", "Multiplicative number theory"],
        "hypotheses": ["Unconditional."],
        "partial_results": ["Structural density constraints on sparse totient sets."],
        "obstacles": [],
        "open_problems": ["Exact behavior of extremal preimage ratios."],
        "cross_references": ["ford1998", "erdos1958"],
        "pages": "arXiv:1907.09847",
        "relevance": "Connects preimage ratios and density to Carmichael's conjecture."
    },
    {
        "id": "li_sha2024",
        "title": "On Euler's totient function of polynomials over finite fields",
        "authors": ["Xiumei Li", "Min Sha"],
        "year": 2024,
        "venue": "arXiv:2401.17727",
        "doi": "10.48550/arXiv.2401.17727",
        "url": "https://arxiv.org/abs/2401.17727",
        "publication_status": "preprint",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2024_eulers_totient_polynomials_finite_fields.pdf",
        "text": "literature/text/2024_eulers_totient_polynomials_finite_fields.txt",
        "summary": "Investigates function-field (polynomial over F_q) analogues of Carmichael's conjecture, Sierpinski's conjecture, and Erdos's conjecture for Euler's totient function.",
        "definitions": ["Polynomial Euler totient phi_q(f) over F_q[x]."],
        "theorems": ["Function-field analogues of Carmichael's and Sierpinski's conjectures."],
        "lemmas": ["Irreducible polynomial factorization and totient multiplicity in F_q[x]."],
        "techniques": ["Function-field arithmetic", "Polynomial totient preimages"],
        "hypotheses": ["Over F_q[x]."],
        "partial_results": ["Shows where Carmichael's conjecture holds or fails in the polynomial setting."],
        "obstacles": ["Translating function-field arguments back to Z requires overcoming archimedean/carry obstructions."],
        "open_problems": ["Integer analogue."],
        "cross_references": ["ford1998", "ford1999"],
        "pages": "arXiv:2401.17727",
        "relevance": "Provides a valuable comparative lens (what makes Z different from F_q[x])."
    },
    {
        "id": "shannon_shiue_he2025",
        "title": "On the special cases of Carmichael's totient conjecture",
        "authors": ["Anthony G. Shannon", "Peter J.-S. Shiue", "Tian-Xiao He"],
        "year": 2025,
        "venue": "Notes on Number Theory and Discrete Mathematics 31(3), 504-534",
        "doi": "10.7546/nntdm.2025.31.3.504-534",
        "url": "https://nntdm.net/papers/nntdm-31/NNTDM-31-3-504-534.pdf",
        "publication_status": "peer-reviewed",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2025_shannon_shiue_he_special_cases_carmichaels_conjecture.pdf",
        "text": "literature/text/2025_shannon_shiue_he_special_cases_carmichaels_conjecture.txt",
        "summary": "Analyzes special families of totient values (such as 2^k, 2p^s, and structured products) and explicit totient-preserving transformations verifying Carmichael's conjecture on those families.",
        "definitions": ["Preimage sets X_k = {n : phi(n) = k} for structured k."],
        "theorems": ["Multiplicity lower bounds and explicit pairings for special totient families."],
        "lemmas": ["Explicit totient-preserving swaps for structured prime powers."],
        "techniques": ["Constructive prime-power pairings", "Elementary totient equations"],
        "hypotheses": ["Restricted to structured families of k."],
        "partial_results": ["Verifies A(k) != 1 for several explicit infinite families."],
        "obstacles": ["Does not cover arbitrary composite k with many prime factors."],
        "open_problems": ["General composite k."],
        "cross_references": ["carmichael1922", "he2026"],
        "pages": "NNTDM 31(3), pp. 504-534",
        "relevance": "Recent catalog of explicit constructive totient-preserving transformations on structured families."
    },
    {
        "id": "he2026",
        "title": "The Family X_{qp^s} for Distinct Primes q, p in Connection with Carmichael's Totient Conjecture",
        "authors": ["Tian-Xiao He"],
        "year": 2026,
        "venue": "arXiv:2610.34808",
        "doi": "10.48550/arXiv.2610.34808",
        "url": "https://arxiv.org/abs/2610.34808",
        "publication_status": "preprint (unrefereed)",
        "access_status": "open-access-downloaded",
        "pdf": "literature/pdf/2026_he_family_Xqps_carmichaels_totient_conjecture.pdf",
        "text": "literature/text/2026_he_family_Xqps_carmichaels_totient_conjecture.txt",
        "summary": "Studies preimage sets X_{qp^s} = {n : phi(n) = q p^s} for distinct primes q, p, characterizing emptiness and multiplicity >= 2 in connection with Carmichael's conjecture.",
        "definitions": ["X_{qp^s} = phi^{-1}(q p^s)."],
        "theorems": ["Classification of |X_{qp^s}| for distinct primes q, p (preprint; verify independently)."],
        "lemmas": ["Case analysis on p-1 and q-1 factorizations."],
        "techniques": ["Inverse totient enumeration for 2-prime-factor totients"],
        "hypotheses": ["Unconditional (unrefereed preprint)."],
        "partial_results": ["Resolves special two-prime-factor totient families."],
        "obstacles": ["Does not generalize directly to arbitrary omega(phi(n))."],
        "open_problems": ["Higher omega(k) families."],
        "cross_references": ["shannon_shiue_he2025"],
        "pages": "arXiv:2610.34808",
        "relevance": "Latest 2026 preprint on structured inverse totient families."
    },
]


def main() -> None:
    index_entries = []
    for p in PAPERS:
        sha256 = None
        pdf_bytes = 0
        txt_bytes = 0
        if p["pdf"]:
            pdf_path = ROOT / p["pdf"]
            if pdf_path.exists():
                data = pdf_path.read_bytes()
                sha256 = hashlib.sha256(data).hexdigest()
                pdf_bytes = len(data)
        if p["text"]:
            txt_path = ROOT / p["text"]
            if txt_path.exists():
                txt_bytes = txt_path.stat().st_size

        note_rel = f"literature/notes/{p['id']}.md"
        note_path = ROOT / note_rel
        note_md = f"""# {p['id']} — {p['title']}

- **Identifier**: `{p['id']}`
- **Title**: {p['title']}
- **Authors**: {', '.join(p['authors'])}
- **Year**: {p['year']}
- **Venue**: {p['venue']}
- **DOI**: `{p['doi'] or 'N/A'}`
- **Original URL**: {p['url'] or 'N/A'}
- **Publication Status**: {p['publication_status']}
- **Access Status**: {p['access_status']}
- **Local PDF**: `{p['pdf'] or 'Not downloaded (see access status)'}`
- **Extracted Text**: `{p['text'] or 'N/A'}`
- **SHA-256**: `{sha256 or 'N/A'}`
- **Exact Pages**: {p['pages']}

## Mathematical Summary
{p['summary']}

## Definitions Introduced
{chr(10).join('- ' + x for x in p['definitions']) or '- None recorded'}

## Main Theorems
{chr(10).join('- ' + x for x in p['theorems']) or '- None recorded'}

## Relevant Lemmas
{chr(10).join('- ' + x for x in p['lemmas']) or '- None recorded'}

## Proof Techniques
{chr(10).join('- ' + x for x in p['techniques']) or '- None recorded'}

## Hypotheses Used
{chr(10).join('- ' + x for x in p['hypotheses']) or '- None'}

## Partial Results
{chr(10).join('- ' + x for x in p['partial_results']) or '- None recorded'}

## Mathematical Obstacles Identified
{chr(10).join('- ' + x for x in p['obstacles']) or '- None recorded'}

## Open Problems
{chr(10).join('- ' + x for x in p['open_problems']) or '- None recorded'}

## Cross-References
{', '.join(f'`{c}`' for c in p['cross_references']) or 'None'}

## Relevance to a General Proof
{p['relevance']}
"""
        note_path.write_text(note_md, encoding="utf-8")

        entry = dict(p)
        entry["sha256"] = sha256
        entry["pdf_bytes"] = pdf_bytes
        entry["text_bytes"] = txt_bytes
        entry["note"] = note_rel
        index_entries.append(entry)

    index_path = ROOT / "literature" / "index.json"
    index_path.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "generated": "2026-12-13",
                "count": len(index_entries),
                "downloaded_pdfs": sum(1 for e in index_entries if e["sha256"]),
                "papers": index_entries,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(f"Wrote {len(index_entries)} notes and literature/index.json ({sum(1 for e in index_entries if e['sha256'])} PDFs verified).")


if __name__ == "__main__":
    main()
