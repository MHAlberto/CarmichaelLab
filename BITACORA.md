# Bitácora de Investigación — CarmichaelLab

Registro cronológico de la construcción del laboratorio y de cada sesión de investigación matemática de **Astra** sobre la **conjetura de Carmichael** ($\forall n > 0,\ \exists m \neq n,\ \varphi(m) = \varphi(n)$).

> **Estado actual de la conjetura:** **ABIERTA**  
> **Teoremas verificados en Lean 4:** 64 (0 `sorry`, 0 `admit`, 0 axiomas propios)  
> **Última actualización:** 13 de diciembre de 2026

---

## Índice cronológico

- [Hito 0 — Infraestructura científica y publicación inicial](#hito-0--infraestructura-científica-y-publicación-inicial)
- [Hito 1 — Protocolo de investigación para Astra](#hito-1--protocolo-de-investigación-para-astra)
- [Hito 2 — Sesión 1 de Astra: Soportes, Pomerance y `HYP-001`](#hito-2--sesión-1-de-astra-soportes-pomerance-y-hyp-001)
- [Hito 3 — Sesión 2 de Astra: Menor no-divisor $Q = q^a$, `HYP-002` y `HYP-003`](#hito-3--sesión-2-de-astra-menor-no-divisor-q--qa-hyp-002-y-hyp-003)
- [Hito 4 — Experimento numérico `EXP-001`: Exploración de `HYP-001`, `HYP-002` y `HYP-003`](#hito-4--experimento-numérico-exp-001-exploración-de-hyp-001-hyp-002-y-hyp-003)
- [Hito 5 — Sesión 3 de Astra: Cadenas de primos (`STR-005`), `HYP-004` y módulo excepcional de Siegel](#hito-5--sesión-3-de-astra-cadenas-de-primos-str-005-hyp-004-y-módulo-excepcional-de-siegel)

---

## Hito 0 — Infraestructura científica y publicación inicial
**Fecha:** 13 de diciembre de 2026 · **Commit:** `f1025ab`

Se diseñó y desplegó un entorno de investigación matemática reproducible y verificado en Windows 10 x64, subido a [MHAlberto/CarmichaelLab](https://github.com/MHAlberto/CarmichaelLab):

- **Auditoría y versiones exactas:** [environment/SYSTEM.md](environment/SYSTEM.md), [environment/VERSIONS.md](environment/VERSIONS.md), [ENVIRONMENT_REPORT.md](ENVIRONMENT_REPORT.md).
- **Corpus bibliográfico:** 18 artículos clave indexados (Carmichael 1907/1922, Klee 1947/1969, Erdős 1958, Pomerance 1974, Masai–Vallette 1982, Schlafly–Wagon 1994, Ford 1998/1999, Luca–Pollack 2011, trabajos recientes 2019–2026), con **11 PDFs de acceso abierto descargados** y verificados con SHA-256: [LITERATURE_INDEX.md](LITERATURE_INDEX.md), [literature/references.bib](literature/references.bib), [literature/SEARCH_LOG.md](literature/SEARCH_LOG.md).
- **Base de conocimiento inicial:** definiciones, teoremas clásicos, equivalencias y técnicas en [KNOWLEDGE_INDEX.md](KNOWLEDGE_INDEX.md) y [knowledge/](knowledge/).
- **Herramientas computacionales y formales:**
  - Python 3.12 (`uv`) con `sympy`, `gmpy2`, `FactoredInt`, buscador local `clab-search` y 11/11 pruebas pasadas ([python/](python/)).
  - Rust `1.100.1` con aritmética exacta `num-bigint`, paralelismo `rayon`, certificados de Pratt y CLI JSON `carmichaellab-cli` ([rust/](rust/)).
  - PARI/GP `2.19.1` operativo ([pari/examples.gp](pari/examples.gp)).
  - Lean 4 `4.36.0` + Mathlib `v4.36.0` (9,117 archivos precompilados) con el enunciado exacto `CarmichaelConjecture : Prop` ([lean/CarmichaelLab/Conjecture.lean](lean/CarmichaelLab/Conjecture.lean)) y prueba formal inicial de $4 \mid n$ ([lean/CarmichaelLab/KnownResults.lean](lean/CarmichaelLab/KnownResults.lean)).
  - Plantilla de artículo científico en inglés (`amsart`) compilada en [paper/main.tex](paper/main.tex) → [paper/main.pdf](paper/main.pdf).

---

## Hito 1 — Protocolo de investigación para Astra
**Fecha:** 13 de diciembre de 2026

Se configuró el protocolo permanente de rigor epistémico y optimización de contexto para **Astra** (el investigador matemático principal):
- [AGENTS.md](AGENTS.md) — Reglas de inicio de sesión, filtro obligatorio de la Barrera de Pomerance, poda adversarial y auditoría de axiomas en Lean 4.
- [ASTRA_START.md](ASTRA_START.md), [PROBLEM.md](PROBLEM.md), [NOTATION.md](NOTATION.md), [TOOLS.md](TOOLS.md), [FAILED_STRATEGIES.md](FAILED_STRATEGIES.md).

---

## Hito 2 — Sesión 1 de Astra: Soportes, Pomerance y `HYP-001`
**Fecha:** 13 de diciembre de 2026 · **Commit:** `b78990e`

Astra trazó el mapa de las tres primeras estrategias ([STR-001-003.md](research/strategies/STR-001-003.md)), formalizó **29 teoremas nuevos en Lean 4** y documentó **4 refutaciones adversariales** ([FAIL-001-004.md](research/failed_attempts/FAIL-001-004.md)):

- **Lemas estructurales (`LEM-005` a `LEM-008`):** [LEM-005-008.md](research/lemmas/LEM-005-008.md) · [Support.lean](lean/CarmichaelLab/Support.lean) · [Closure.lean](lean/CarmichaelLab/Closure.lean)
  - Criterios exactos (*si y solo si*) de eliminación e inserción individual de primos.
  - Formalización en Lean 4 de la suficiencia de Pomerance (`LEM-007`) y reducción exacta de los enteros de Pomerance a cuadrados $a^2$ de enteros libres de cuadrados (`LEM-008`).
- **Intercambio simultáneo de soportes (`LEM-009`):** [LEM-009.md](research/lemmas/LEM-009.md) · [Exchange.lean](lean/CarmichaelLab/Exchange.lean)
  - Criterio exacto para construir un compañero $m \neq n$ añadiendo y quitando varios primos simultáneamente.
- **Poda adversarial destacada (`FAIL-003`):** [ClosureExample.lean](lean/CarmichaelLab/ClosureExample.lean)
  - Refutación del cierre débil libre de cuadrados con $a = 1806 = 2 \cdot 3 \cdot 7 \cdot 43$.
  - Certificado en Lean de la transformación mixta sobre $n = 1806^2$: $\varphi(3\,261\,636) = \varphi(2\,355\,626) = 910\,224$.
- **Primer primo ausente y formulación de `HYP-001` (`LEM-010`):** [LEM-010.md](research/lemmas/LEM-010.md) · [FirstGap.lean](lean/CarmichaelLab/FirstGap.lean)
  - Si existe un entero de Pomerance $n$ y $r$ es el menor primo con $r \nmid n$, necesariamente $r - 1 \nmid \varphi(P_{<r}^2)$ (con $P_{<r} = \prod_{\ell < r}\ell$).
  - **Hipótesis `HYP-001`:** para todo primo $r$, $r - 1 \mid \varphi(P_{<r}^2)$. Su demostración excluiría todos los enteros de Pomerance.
- **Auditoría formal:** [auditoria-2026-12-13.md](research/proofs/auditoria-2026-12-13.md).

---

## Hito 3 — Sesión 2 de Astra: Menor no-divisor $Q = q^a$, `HYP-002` y `HYP-003`
**Fecha:** 13 de diciembre de 2026 · **Commit:** `b78990e`

Al notar que `HYP-001` imponía un techo demasiado estricto (primos $< 2q^2$, rozando Linnik con exponente $2$), Astra cambió de variable hacia **el menor entero positivo $Q$ que no divide a $\varphi(n)$** ([STR-004.md](research/strategies/STR-004.md)), añadiendo **16 teoremas nuevos en Lean 4** (46 acumulados):

- **`LEM-011` ([Deficit.lean](lean/CarmichaelLab/Deficit.lean)):** El subcaso $r = 2q^2 + 1$ de `HYP-001` se cierra módulo 3 (solo es primo para $q = 3$, donde $k = 1$ da $7$).
- **`LEM-012` y `LEM-013` ([LEM-011-014.md](research/lemmas/LEM-011-014.md) · [Dyadic.lean](lean/CarmichaelLab/Dyadic.lean) · [Progressions.lean](lean/CarmichaelLab/Progressions.lean)):** Bajo Pomerance, el menor no-divisor de $\varphi(n)$ es necesariamente $Q = q^a$ con **$q$ primo impar y $a \ge 2$** (base $2$ descartada en Lean 4 mediante el Postulado de Bertrand).
- **`LEM-014` → `HYP-002` ([Progressions.lean](lean/CarmichaelLab/Progressions.lean)):** A lo sumo hay $a - 2$ primos de la forma $p = 1 + qk$ con $1 \le k < q^a$ y $q \nmid k$.
- **`LEM-015` ([FAIL-005-006.md](research/failed_attempts/FAIL-005-006.md) · [Multipliers.lean](lean/CarmichaelLab/Multipliers.lean)):** Demostrado en Lean 4 que ninguna lista finita fija de multiplicadores $k$ puede servir para todos los primos $q$; el multiplicador debe depender de $q$.
- **`LEM-016` → `HYP-003` ([LEM-016.md](research/lemmas/LEM-016.md) · [Weighted.lean](lean/CarmichaelLab/Weighted.lean)):** Extiende el conjunto de cofactores admisibles desde $k < q^a$ hasta todo $k \mid \operatorname{mcm}(1, \dots, q^a - 1)$ y pondera primos $p = 1 + q^j k$ con peso $j$. Formalizada la cadena `HYP-002` $\Rightarrow$ `HYP-003` $\Rightarrow$ inexistencia de enteros de Pomerance.
- **Auditoría formal:** [auditoria-sesion-2.md](research/proofs/auditoria-sesion-2.md).

---

## Hito 4 — Experimento numérico `EXP-001`: Exploración de `HYP-001`, `HYP-002` y `HYP-003`
**Fecha:** 13 de diciembre de 2026

Se escribió y ejecutó [python/experiments/exp001_hyp003_explorer.py](python/experiments/exp001_hyp003_explorer.py) para explorar numéricamente las tres hipótesis antes de diseñar la Sesión 3:

- **`HYP-002` ($a = 2$, 167 primos impares $q \le 1000$):** **0 fallos**. El peor caso fue $q = 521$, donde el techo permitido era $k < 271\,441$ y el primer testigo apareció ya en $k = 32$ ($p = 16\,673$, apenas el $0.01\%$ del techo).
- **Exponentes mayores ($a = 2, 3, 4$):** El número de testigos disponibles crece exponencialmente frente a los $a - 1$ necesarios (por ejemplo, para $q = 13, a = 4$ se necesitan $3$ y hay $2\,443$ solo en `HYP-002`).
- **`HYP-003`:** Confirmada la abundancia de cofactores adicionales $k > q^2$ en $\mathcal{C}_{q^2}$ (e.g., $q = 3 \to k = 10, 14, 20$; $q = 7 \to k = 54, 60, 66$).
- **`HYP-001` (5,133 primos $r \le 50\,000$):** **0 fallos**.

---

## Hito 5 — Sesión 3 de Astra: Cadenas de primos (`STR-005`), `HYP-004` y módulo excepcional de Siegel
**Fecha:** 13 de diciembre de 2026

Astra desarrolló una quinta estrategia ([STR-005.md](research/strategies/STR-005.md)) conectando el conteo de cofactores con **cadenas de primos** y la distribución de primos en progresiones aritméticas, añadiendo **18 teoremas nuevos en Lean 4** (**64 auditados acumulados**, 0 `sorry`, 0 axiomas propios):

- **Obstrucciones por cadenas de primos (`LEM-017` a `LEM-020`):** [LEM-017-019.md](research/lemmas/LEM-017-019.md) · [LEM-020.md](research/lemmas/LEM-020.md) · [ChainObstruction.lean](lean/CarmichaelLab/ChainObstruction.lean) · [ChainCount.lean](lean/CarmichaelLab/ChainCount.lean) · [ChainCover.lean](lean/CarmichaelLab/ChainCover.lean)
  - Desigualdad necesaria formalizada en Lean 4 bajo Pomerance ($Q = q^a$ primer no-divisor de $\varphi(n)$):
    $$N_q(X) \le B_Q(X) + \left\lfloor\frac{X}{q^{a-1}}\right\rfloor + a - 2.$$
  - Formulación de **`HYP-004`** (inversión estricta de esa desigualdad para algún $X$ en cada par $(q, a)$).
- **Reducción analítica en prosa (pendiente de formalización y revisión independiente):** [STR-005.md](research/strategies/STR-005.md)
  - Usando los lemas 3.1 (cadenas de primos) y 2.4 (primos en progresiones aritméticas) de Ford–Luca–Pomerance (2010), consultados localmente con `clab-search`, se deduce $B_Q(X) \ll_{B,\epsilon} X Q^{-1/2+\epsilon}$ y se reducen las posibles excepciones a **a lo sumo una sola base prima** en cada intervalo suficientemente grande $Y \le q^a \le Y^C$, asociada a un posible cero excepcional de Siegel.
- **Poda adversarial (`FAIL-007` y `FAIL-008`):** [FAIL-007-008.md](research/failed_attempts/FAIL-007-008.md)
  - Refutación con $q = 3, k = 140$ ($p = 421$) de que los productos $uv$ ($u,v < q^2$) cubran todos los testigos de `HYP-003`.
  - Refutación con $b = 1806 \cdot 97$ de la igualdad recíproca en el conteo de obstrucciones por cadenas.
- **Auditoría formal:** [auditoria-sesion-3.md](research/proofs/auditoria-sesion-3.md).

---

## Próximos pasos previstos

1. **Rama 1 (Pomerance / `STR-005`):** Investigar cómo eliminar el posible módulo excepcional de Siegel (buscando una cota inferior de $N_q(Q^B)$ del orden de $Q^{B-1/3}$ sin asumir inexistencia de ceros de Siegel) y acotar las escalas pequeñas.
2. **Rama 2 (Fuera de Pomerance / `LEM-009`):** Construir una transformación general que preserve el totiente o caracterizar las obstrucciones a intercambios de soportes para los posibles contraejemplos fuera de Pomerance.
3. **Manuscrito final:** Cuando existan teoremas originales definitivos y verificados, consolidarlos en [paper/main.tex](paper/main.tex).
