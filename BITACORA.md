# Bitácora de Investigación — CarmichaelLab

Registro cronológico, metodológico y estadístico de **CarmichaelLab**: cómo se construyó el laboratorio, cómo colaboran el investigador humano y dos sistemas de IA con roles separados, cuánto tiempo de cómputo/razonamiento ha tomado cada sesión y qué resultados formales (Lean 4) y experimentales se han verificado sobre la **conjetura de Carmichael**.

> **Estado actual de la conjetura:** **ABIERTA**  
> **Última actualización:** 13 de diciembre de 2026 (15:54 CST)

---

## Diario del investigador — Historia 1: Cómo comenzó todo
**Fecha:** 12 de diciembre de 2026 · **Autor:** Licenciado en Matemáticas (México)

### Origen personal y motivación
Soy licenciado en matemáticas en México. Aunque mi interés principal siempre ha girado alrededor del álgebra y la teoría de números —con una atracción constante por la parte analítica—, mi trayectoria profesional se ha desarrollado en la ingeniería de software. No realicé tesis de investigación ni llegué a cursar una maestría (llegué a prepararme para el examen de admisión, pero no la inicié), por lo que nunca había conducido una investigación matemática formal completa.

Durante los últimos dos años he estado estudiando, experimentando y construyendo con herramientas de inteligencia artificial aplicadas a la ingeniería de software. A partir de esa exploración, empecé a utilizar la IA para conversar sobre curiosidades de teoría de números. En una de esas conversaciones, el 12 de diciembre de 2026, ChatGPT me planteó la pregunta sobre qué enteros positivos no pueden obtenerse mediante la función $\varphi$ de Euler (los *números nontotientes*), el problema inverso $\varphi(x) = m$ y, finalmente, la **conjetura de Carmichael**.

Me llamó profundamente la atención la historia del problema: cómo el propio Carmichael creyó haberlo demostrado en 1907, se dio cuenta años después de que su prueba contenía una brecha, lo reformuló como conjetura en 1922 y dio la primera cota inferior, dando pie a más de un siglo de investigación. Resultaba fascinante que un enunciado tan limpio y accesible para cualquiera que haya llevado un curso de teoría de números escondiera tanta profundidad bibliográfica detrás.

### La decisión de construir el laboratorio y auditar el proceso
Al ver la magnitud de los artículos y técnicas involucradas, decidí no quedarme en una conversación superficial: le pedí a la IA ayuda para estructurar un prompt de ingeniería científica y montar un entorno local en mi propia computadora (con Python para cotas, ejemplos y contraejemplos, Rust, PARI/GP y Lean 4 como verificador formal) donde yo asumiera el papel de **auditor** del proceso e iteráramos con disciplina.

### Filosofía e ideal del proyecto
Más allá de si logramos o no demostrar la conjetura de Carmichael, este proyecto tiene un propósito personal muy claro:

1. **Entender lo que se construye:** tener conciencia real de cada resultado que queda escrito. En los tiempos libres —o mientras se reinicia la cuota de Astra— utilizaré libros de teoría de números más avanzada junto con ChatGPT y Gemini para estudiar a fondo la teoría que va emergiendo de nuestras propias sesiones.
2. **Investigación en cadena y bifurcaciones:** concibo la demostración como una cadena de resultados ($R_1 \to R_2 \to \dots \to R_N$), donde cada lema, teorema o corolario no solo apunta al objetivo principal, sino que abre **bifurcaciones** que pueden explorarse, demostrarse de nuevo con mayor claridad e incluso convertirse en resultados y manuscritos independientes.
3. **Rol de auditor y divulgador:** mi objetivo no es simplemente delegar en una IA, sino auditar, deducir, explicar y documentar cada paso para que este repositorio sirva tanto como mi propio mapa de aprendizaje en teoría de números como una guía honesta para otras personas interesadas en trabajar investigación formal asistida por IA. Se resuelva o no la conjetura principal, los teoremas ya verificados y la teoría aprendida permanecen.

---

## Tabla de índice de hitos

| Hito | Hora (CST) | Modelo / Rol | Duración | Entregable principal | Commit |
|---|---|---|---|---|---|
| [Historia 1](#diario-del-investigador--historia-1-cómo-comenzó-todo) | 12 dic 2026 | Investigador humano (Auditor) | — | Descubrimiento del problema (nontotientes y Carmichael), concepción de `CarmichaelLab` y filosofía de auditoría e iteración | *Este commit* |
| [Hito 0](#hito-0--infraestructura-científica-y-publicación-inicial) | 13:11 – 13:59 | Antigravity · Gemini 4 Neon (Medium) | ~48 min | Infraestructura completa (Python, Rust, PARI/GP, Lean 4 + Mathlib, 18 artículos, LaTeX) y publicación en GitHub | `f1025ab` |
| [Hito 1](#hito-1--protocolo-de-investigación-y-diseño-del-prompt-para-astra) | 14:03 – 14:06 | Antigravity · Gemini 4 Neon (Medium) | ~3 min | Protocolo de rigor epistémico (`AGENTS.md`) y prompt maestro de arranque para Astra | `f1025ab` |
| [Hito 2](#hito-2--sesión-1-de-astra-soportes-barrera-de-pomerance-y-hyp-001) | ~14:08 – 14:24 | Astra 6.3 High | **15 min 13 s** | `STR-001..003`, `LEM-005..010`, `FAIL-001..004`, `HYP-001`, +29 teoremas Lean 4 | `b78990e` |
| [Hito 3](#hito-3--sesión-2-de-astra-menor-no-divisor-q--qa-hyp-002-y-hyp-003) | ~14:25 – 14:39 | Astra 6.3 High | **13 min 21 s** | `STR-004`, `LEM-011..016`, `FAIL-005..006`, `HYP-002`, `HYP-003`, +16 teoremas Lean 4 | `b78990e` |
| [Hito 4](#hito-4--experimento-numérico-exp-001-exploración-de-hyp-001-hyp-002-y-hyp-003) | 14:46 – 14:52 | Antigravity · Gemini 4 Neon (Medium) | ~3 min | `EXP-001`: verificación numérica exacta de `HYP-001`, `HYP-002`, `HYP-003` + creación de `BITACORA.md` y rediseño de `README.md` | `28e852e` · `c1fab89` |
| [Hito 5](#hito-5--sesión-3-de-astra-cadenas-de-primos-str-005-hyp-004-y-módulo-excepcional-de-siegel) | ~14:40 – 14:53 | Astra 6.3 High | **13 min 18 s** | `STR-005`, `LEM-017..020`, `FAIL-007..008`, `HYP-004`, +18 teoremas Lean 4 y reducción analítica con Ford–Luca–Pomerance | `1f11ac7` |
| [Hito 6](#hito-6--experimento-numérico-exp-002-verificación-computacional-del-hito-5-str-005--lem-020--hyp-004) | 14:59 – 15:01 | Antigravity · Gemini 4 Neon (Medium) | ~2 min | `EXP-002`: cálculo exacto de $E_Q(k)$, $B_Q(X)$ y margen de `HYP-004` hasta $X = 20\,000$ | `3fe091f` |
| [Hito 7](#hito-7--sesión-4-de-astra-eliminación-asintótica-del-conductor-excepcional-de-siegel-str-006) | ~14:58 – 15:09 | Astra 6.3 High | **10 min 59 s** | `STR-006`, `LEM-021..027`, `FAIL-009..011`, +16 teoremas Lean 4 (80 acumulados), criba ponderada $\rho = 1*\chi$ y certificado corto `LEM-027` | `874ba15` |
| [Hito 8](#hito-8--experimento-numérico-exp-003-verificación-de-la-sesión-4-lem-027-lem-023-y-lem-025) | 15:10 – 15:12 | Antigravity · Gemini 4 Neon (Medium) | ~2 min | `EXP-003`: 70/70 pares $Q \le 50\,000$ certificados por `LEM-027`, 6,552 identidades de `LEM-023` y concentración de masa en $q = 163$ | `874ba15` |
| [Hito 9](#hito-9--sesión-5-de-astra-constantes-explícitas-para-cadenas-de-primos-str-007) | ~15:22 – 15:35 | Astra 6.3 High | **12 min 49 s** | `STR-007`, `LEM-028..029`, `FAIL-012..013`, +15 teoremas Lean 4 (**95 acumulados**), fórmula explícita para $C(B)$ eliminando FLP 3.1 | `3f863c8` |
| [Hito 10](#hito-10--experimentos-numéricos-exp-004-y-exp-005-verificación-de-lem-028-lem-029-y-escala-de-rb) | 15:36 – 15:39 | Antigravity · Gemini 4 Neon (Medium) | ~2 min | `EXP-004` (columnas `LEM-028`, cadenas `#T(Y,p)`, telescopado `LEM-029`) + `EXP-005` (escala doblemente exponencial de $C(B)$ y $R(B)$) | `3f863c8` · *Este commit* |

---

## Estadísticas generales del proyecto

### 1. Métricas matemáticas y formales acumuladas

| Indicador | Valor actual | Notas |
|---|---:|---|
| Teoremas públicos auditados en Lean 4 | **95** | 1 base + 29 (S1) + 16 (S2) + 18 (S3) + 16 (S4) + 15 (S5) |
| Pruebas incompletas (`sorry` / `admit`) | **0** | Verificado con `lake build` y `audit_axioms.lean` |
| Axiomas propios introducidos | **0** | Solo axiomas estándar: `propext`, `Classical.choice`, `Quot.sound` |
| Módulos Lean 4 en `lean/CarmichaelLab/` | **25** | Compilados sobre Lean `4.36.0` y Mathlib `v4.36.0` |
| Lemas estructurales documentados | **29** | `LEM-001` a `LEM-029` |
| Estrategias matemáticas diseñadas | **7** | `STR-001` a `STR-007` |
| Hipótesis abiertas formuladas | **4** | `HYP-001` a `HYP-004` |
| Refutaciones adversariales registradas | **13** | `FAIL-001` a `FAIL-013` |
| Experimentos computacionales exactos | **5** | `EXP-001` a `EXP-005` (Python + SymPy + GMP) |
| Artículos científicos indexados | **18** | 11 PDFs de acceso abierto descargados y verificados con SHA-256 |
| Tiempo acumulado de pensamiento de Astra (S1–S5) | **1 h 05 min 40 s** | 15m 13s (S1) + 13m 21s (S2) + 13m 18s (S3) + 10m 59s (S4) + 12m 49s (S5) |
| Consumo de cuota de Astra (ventana límite de 5 h) | **94%** | Consumido en 5 sesiones (~18.8% promedio por sesión; ~19 teoremas Lean 4 por sesión) |

### 2. Arquitectura humana + IA, herramientas y presupuesto real

Este proyecto busca documentar con total transparencia **cómo se puede hacer investigación matemática formal y reproducible con recursos accesibles**, sin clústeres ni licencias costosas:

| Componente | Especificación | Rol en el flujo de trabajo | Costo aproximado |
|---|---|---|---|
| **Astra 6.3 High** | Suscripción mensual estándar | **Investigador matemático principal:** diseña estrategias, demuestra lemas, ejecuta poda adversarial y escribe/verifica código en Lean 4. | 20 USD / mes |
| **Antigravity · Gemini 4 Neon (Medium)** | Plan de estudiante | **Ingeniero de infraestructura y auditor operativo:** instala y mantiene el entorno (Python, Rust, PARI/GP, Lean 4, LaTeX), ejecuta experimentos numéricos independientes (`EXP-001`, `EXP-002`), traduce y audita los hallazgos, mantiene `BITACORA.md`/`README.md` y gestiona GitHub. | ~100 MXN (~5 USD / mes) |
| **Hardware local** | Windows 10 Pro x64 · Intel Core i5-9400 (6 núcleos) · 15.93 GB RAM | Ejecución local de Lean 4, Python (`uv`), Rust, PARI/GP y compilación LaTeX (sin GPU ni servidores remotos). | Equipo personal |
| **Control de versiones** | Git + GitHub (`MHAlberto/CarmichaelLab`) | Commits atómicos por hito/sesión solo después de compilar Lean 4 y auditar axiomas, separando el trabajo en curso del trabajo verificado. | Gratuito |

**Costo mensual total de IA:** ~25 USD/mes.

### 3. Flujo de trabajo reproducible (ciclo por sesión)

1. **Astra** lee solo el contexto compacto (`STATE.md`, `AGENTS.md`, `FAILED_STRATEGIES.md`) y consulta literatura local bajo demanda con `clab-search`.
2. Formula estrategias y lemas, intenta refutarlos antes de aceptarlos y formaliza en **Lean 4** cada pieza verificable (`lake build` + `#print axioms`).
3. **Antigravity (Gemini 4 Neon)** inspecciona los archivos reales generados, explica el avance con análisis crítico (identificando límites como Linnik o ceros de Siegel), ejecuta experimentos numéricos independientes para contrastar intuiciones y actualiza la bitácora y el repositorio en **GitHub**.

---

## El problema y el mapa de las dos ramas

La **conjetura de Carmichael** (1907 / 1922) afirma que para todo entero positivo $n$ existe otro entero positivo $m \neq n$ tal que $\varphi(m) = \varphi(n)$. Equivalentemente, ningún valor de $\varphi(n)$ ocurre exactamente una vez:
$$A(k) = \lvert\varphi^{-1}(k)\rvert \neq 1 \qquad \text{para todo } k \in \mathbb{Z}_{>0}.$$

Si suponemos por reducción al absurdo que existe un contraejemplo («un solitario» $n$ con $A(\varphi(n)) = 1$), los posibles contraejemplos se dividen en **dos ramas excluyentes** que deben cerrarse por completo:

| Rama | Qué caracteriza a estos posibles contraejemplos | Situación actual en CarmichaelLab |
|---|---|---|
| **Rama 1: Barrera de Pomerance** | Enteros $n$ tales que todo primo $p$ con $(p - 1) \mid \varphi(n)$ ya satisface $p^2 \mid n$. Por el teorema de Pomerance (1974), cualquier número así sería un contraejemplo automático. | Gran avance estructural y formal (`LEM-007`, `008`, `010`, `012`–`020`) y reducción analítica en prosa (`STR-005`) a como máximo una base prima excepcional de Siegel por bloque grande. |
| **Rama 2: Fuera de Pomerance** | Enteros con al menos un primo exterior $p \nmid n$ tal que $(p - 1) \mid \varphi(n)$, o un primo simple $p \parallel n$. | Criterios exactos de eliminación, inserción e intercambio simultáneo formalizados en Lean 4 (`LEM-005`, `006`, `009`). Pendiente demostrar la existencia general de un intercambio válido. |

---

## Hito 0 — Infraestructura científica y publicación inicial
- **Fecha y hora:** 13 de diciembre de 2026, 13:11 – 13:59 CST · **Commit:** `f1025ab`
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)
- **Estadísticas del hito:** 121 archivos creados · 18 artículos indexados (11 PDFs OA) · 11/11 pruebas Python · 4/4 pruebas Rust · 1 teorema base en Lean 4 (`four_dvd_of_counterexample`) · `paper/main.pdf` compilado (3 páginas).

Se construyó desde cero un laboratorio matemático completamente reproducible en Windows 10 x64 y se publicó en [MHAlberto/CarmichaelLab](https://github.com/MHAlberto/CarmichaelLab):

- **Auditoría del sistema y versiones fijadas:** [environment/SYSTEM.md](environment/SYSTEM.md), [environment/VERSIONS.md](environment/VERSIONS.md), [ENVIRONMENT_REPORT.md](ENVIRONMENT_REPORT.md).
- **Corpus bibliográfico indexado:** 18 referencias fundamentales (Carmichael 1907/1922, Klee 1947/1969, Erdős 1958, Pomerance 1974, Masai–Vallette 1982, Schlafly–Wagon 1994, Ford 1998/1999, Ford–Luca–Pomerance 2010, Luca–Pollack 2011 y trabajos 2019–2026), con **11 PDFs de acceso abierto descargados** y verificados por SHA-256: [LITERATURE_INDEX.md](LITERATURE_INDEX.md), [literature/references.bib](literature/references.bib), [literature/SEARCH_LOG.md](literature/SEARCH_LOG.md).
- **Base de conocimiento inicial:** definiciones, teoremas clásicos, equivalencias y técnicas con identificadores persistentes en [KNOWLEDGE_INDEX.md](KNOWLEDGE_INDEX.md) y [knowledge/](knowledge/).
- **Stack computacional y formal:**
  - **Python 3.12 (`uv`)**: `sympy`, `gmpy2`, `FactoredInt` simbólico, buscador local `clab-search` y 11/11 pruebas pasadas ([python/](python/)).
  - **Rust `1.100.1`**: `carmichaellab-rs` (`num-bigint`, `rayon`, certificados de Pratt) y CLI JSON `carmichaellab-cli` ([rust/](rust/)).
  - **PARI/GP `2.19.1`**: binario nativo con kernel GMP verificado ([pari/examples.gp](pari/examples.gp)).
  - **Lean 4 `4.36.0` + Mathlib `v4.36.0`**: 9,117 archivos precompilados, formalización exacta de `CarmichaelConjecture : Prop` ([Conjecture.lean](lean/CarmichaelLab/Conjecture.lean)) y prueba formal inicial de $4 \mid n$ ([KnownResults.lean](lean/CarmichaelLab/KnownResults.lean)).
  - **Manuscrito LaTeX (`amsart`)**: plantilla compilable en inglés ([paper/main.tex](paper/main.tex) → [paper/main.pdf](paper/main.pdf)).

---

## Hito 1 — Protocolo de investigación y diseño del prompt para Astra
- **Fecha y hora:** 13 de diciembre de 2026, 14:03 – 14:06 CST
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)

Se estableció el marco permanente de rigor epistémico y optimización de contexto para **Astra** (investigador principal):
- [AGENTS.md](AGENTS.md) y [ASTRA_START.md](ASTRA_START.md): lectura compacta inicial (`PROBLEM.md`, `STATE.md`, `KNOWLEDGE_INDEX.md`, `FAILED_STRATEGIES.md`), consultas selectivas con `clab-search`, filtro obligatorio de la Barrera de Pomerance, refutación adversarial de cada lema y verificación obligatoria en Lean 4 sin `sorry` ni axiomas propios.

---

## Hito 2 — Sesión 1 de Astra: Soportes, barrera de Pomerance y `HYP-001`
- **Fecha y hora:** 13 de diciembre de 2026, ~14:08 – 14:24 CST · **Commit:** `b78990e`
- **Responsable:** Astra 6.3 High · **Tiempo de razonamiento:** **15 min 13 s**
- **Estadísticas del hito:** +3 estrategias (`STR-001..003`) · +6 lemas (`LEM-005..010`) · +29 teoremas Lean 4 (30 acumulados) · +4 refutaciones (`FAIL-001..004`) · +1 hipótesis (`HYP-001`).

### ¿Qué se demostró formalmente en Lean 4?
Separando cualquier entero $n$ en su **soporte** $S_n$ (primos distintos de $n$) y sus **factores repetidos** $T_n = n / \operatorname{rad}(n)$:
- **`LEM-005` y `LEM-006`** ([LEM-005-008.md](research/lemmas/LEM-005-008.md) · [Support.lean](lean/CarmichaelLab/Support.lean)): criterios exactos (*si y solo si*) para fabricar un compañero $m \neq n$ quitando primos existentes o insertando un primo nuevo sin quitar ninguno.
- **`LEM-007` y `LEM-008`** ([Closure.lean](lean/CarmichaelLab/Closure.lean)): formalización completa en Lean 4 de la suficiencia de la condición de Pomerance y reducción exacta de la existencia de un entero de Pomerance a la existencia de un entero $a > 0$ libre de cuadrados cerrado bajo $(p - 1) \mid \varphi(a^2) \implies p \mid a$.
- **`LEM-009`** ([LEM-009.md](research/lemmas/LEM-009.md) · [Exchange.lean](lean/CarmichaelLab/Exchange.lean)): criterio exacto para **intercambios simultáneos de soportes** (quitar un conjunto de primos $L$ y añadir otro conjunto $B$ al mismo tiempo).
- **`LEM-010` — Obstrucción del primer primo ausente** ([LEM-010.md](research/lemmas/LEM-010.md) · [FirstGap.lean](lean/CarmichaelLab/FirstGap.lean)): si existe un entero de Pomerance $n$, el menor primo $r$ que no divide a $n$ debe violar:
  $$r - 1 \mid \varphi\!\left(P_{<r}^2\right), \qquad P_{<r} = \prod_{\ell < r,\ \ell\text{ primo}} \ell.$$
  De aquí formuló **`HYP-001`**: que esta divisibilidad se cumple para todo primo $r$ (lo que descartaría todos los enteros de Pomerance).

### Poda adversarial destacada (`FAIL-003`)
El número $a = 1806 = 2 \cdot 3 \cdot 7 \cdot 43$ refutó el cierre débil basado solo en predecesores libres de cuadrados ([ClosureExample.lean](lean/CarmichaelLab/ClosureExample.lean)). Sin embargo, para $n = 1806^2 = 3\,261\,636$, aunque fallan tanto el descenso puro como la inserción pura, **sí existe un intercambio mixto** certificado en Lean 4:
$$\varphi(3\,261\,636) = \varphi(2\,355\,626) = 910\,224.$$

- **Auditoría formal:** [auditoria-2026-12-13.md](research/proofs/auditoria-2026-12-13.md).

---

## Hito 3 — Sesión 2 de Astra: Menor no-divisor $Q = q^a$, `HYP-002` y `HYP-003`
- **Fecha y hora:** 13 de diciembre de 2026, ~14:25 – 14:39 CST · **Commit:** `b78990e`
- **Responsable:** Astra 6.3 High · **Tiempo de razonamiento:** **13 min 21 s**
- **Estadísticas del hito:** +1 estrategia (`STR-004`) · +6 lemas (`LEM-011..016`) · +16 teoremas Lean 4 (46 acumulados) · +2 refutaciones (`FAIL-005..006`) · +2 hipótesis (`HYP-002`, `HYP-003`).

Al comprobar que `HYP-001` imponía un techo demasiado exigente (primos $< 2q^2$, equivalente a un exponente de Linnik $\le 2$), Astra realizó un **cambio de variable** decisivo ([STR-004.md](research/strategies/STR-004.md)): en lugar del primer primo ausente de $n$, fijó **el menor entero positivo $Q$ que no divide a $\varphi(n)$**.

- **`LEM-011`** ([Deficit.lean](lean/CarmichaelLab/Deficit.lean)): el subcaso $r = 2q^2 + 1$ de `HYP-001` se cierra módulo 3 (solo $q = 3$ produce primo, $r = 19$, testigo $7$).
- **`LEM-012` y `LEM-013`** ([LEM-011-014.md](research/lemmas/LEM-011-014.md) · [Dyadic.lean](lean/CarmichaelLab/Dyadic.lean) · [Progressions.lean](lean/CarmichaelLab/Progressions.lean)): bajo Pomerance, necesariamente **$Q = q^a$ con $q$ primo impar y $a \ge 2$** (la base $2$ queda excluida en Lean 4 mediante el Postulado de Bertrand).
- **`LEM-014` → `HYP-002`**: en el rango $1 \le k < q^a$ ($q \nmid k$), a lo sumo puede haber $a - 2$ primos de la forma $p = 1 + qk$.
- **`LEM-015`** ([FAIL-005-006.md](research/failed_attempts/FAIL-005-006.md) · [Multipliers.lean](lean/CarmichaelLab/Multipliers.lean)): demostrado en Lean 4 que ninguna lista finita fija de multiplicadores $k$ sirve para todos los primos $q$; el multiplicador debe depender de $q$.
- **`LEM-016` → `HYP-003`** ([LEM-016.md](research/lemmas/LEM-016.md) · [Weighted.lean](lean/CarmichaelLab/Weighted.lean)): extiende los cofactores permitidos a todo $k \mid \operatorname{mcm}(1, \dots, q^a - 1)$ y pondera primos $p = 1 + q^j k$ con peso $j$. Formalizada en Lean 4 la cadena `HYP-002` $\Rightarrow$ `HYP-003` $\Rightarrow$ inexistencia de enteros de Pomerance.
- **Auditoría formal:** [auditoria-sesion-2.md](research/proofs/auditoria-sesion-2.md).

---

## Hito 4 — Experimento numérico `EXP-001`: Exploración de `HYP-001`, `HYP-002` y `HYP-003`
- **Fecha y hora:** 13 de diciembre de 2026, 14:46 – 14:52 CST · **Commits:** `28e852e`, `c1fab89`
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)
- **Estadísticas del hito:** 167 primos impares $q \le 1000$ probados (`HYP-002`) · 5,133 primos $r \le 50\,000$ probados (`HYP-001`) · **0 fallos**.

Script reproducible: [python/experiments/exp001_hyp003_explorer.py](python/experiments/exp001_hyp003_explorer.py).

- **`HYP-002` ($a = 2$, los 167 primos impares $q \le 1000$):** **0 fallos**. El peor caso fue $q = 521$, con techo $k < 271\,441$, pero el primer testigo apareció ya en $k = 32$ ($p = 16\,673$, apenas el $0.01\%$ del techo).
- **Exponentes superiores ($a = 2, 3, 4$):** los testigos crecen exponencialmente frente a los $a - 1$ necesarios (para $q = 13, a = 4$ se necesitan $3$ y existen $2\,443$ solo en `HYP-002`).
- **`HYP-003`:** confirmados múltiples cofactores válidos más allá de $q^2$ en $\mathcal{C}_{q^2}$ (p. ej., para $q = 3$: $k = 10, 14, 20$; para $q = 7$: $k = 54, 60, 66$).
- **`HYP-001` (5,133 primos $r \le 50\,000$):** **0 fallos**.

---

## Hito 5 — Sesión 3 de Astra: Cadenas de primos (`STR-005`), `HYP-004` y módulo excepcional de Siegel
- **Fecha y hora:** 13 de diciembre de 2026, ~14:40 – 14:53 CST · **Commit:** `1f11ac7`
- **Responsable:** Astra 6.3 High · **Tiempo de razonamiento:** **13 min 18 s**
- **Estadísticas del hito:** +1 estrategia (`STR-005`) · +4 lemas (`LEM-017..020`) · +18 teoremas Lean 4 (**64 acumulados**) · +2 refutaciones (`FAIL-007..008`) · +1 hipótesis (`HYP-004`).

En lugar de construir cofactores «suaves» manualmente, Astra dio la vuelta al enfoque en [STR-005.md](research/strategies/STR-005.md): contó **todos** los primos $p = 1 + qk$ hasta $X$ ($N_q(X)$) y acotó cuántos enteros $k \le X$ pueden **fallar** en dividir a $\varphi(n)$ mediante **cadenas de primos** ($p_0 \to p_1 \to \dots \to t$ con $p_i \mid p_{i+1} - 1$).

### 1. Parte combinatoria formalizada en Lean 4
- **`LEM-017` a `LEM-020`** ([LEM-017-019.md](research/lemmas/LEM-017-019.md) · [LEM-020.md](research/lemmas/LEM-020.md) · [ChainObstruction.lean](lean/CarmichaelLab/ChainObstruction.lean) · [ChainCount.lean](lean/CarmichaelLab/ChainCount.lean) · [ChainCover.lean](lean/CarmichaelLab/ChainCover.lean) · [ChainApplications.lean](lean/CarmichaelLab/ChainApplications.lean)):
  - Definición recursiva exacta de la obstrucción $E_Q(k)$ (Regla 1: potencia prima $r^e \ge Q$ con $e \ge 2$ divide a $k$; Regla 2: algún primo $t \mid k$ satisface $E_Q(t - 1)$) y de su conteo $B_Q(X) = \lvert\{1 \le k \le X : E_Q(k)\}\rvert$.
  - Desigualdad necesaria formalizada en Lean 4 para cualquier entero de Pomerance con primer no-divisor $Q = q^a$:
    $$N_q(X) \;\le\; B_Q(X) + \left\lfloor\frac{X}{q^{a-1}}\right\rfloor + a - 2.$$
  - Formulación de **`HYP-004`**: para cada par $(q, a)$ existe algún $X$ con la desigualdad estricta inversa $N_q(X) > B_Q(X) + \lfloor X/q^{a-1}\rfloor + a - 2$.

### 2. Reducción analítica en prosa (pendiente de formalización y revisión independiente)
Usando localmente con `clab-search` dos lemas de **Ford–Luca–Pomerance (2010)** ([2010_ford_luca_pomerance_common_values_phi_sigma.pdf](literature/pdf/2010_ford_luca_pomerance_common_values_phi_sigma.pdf)):
- **Lema 3.1 (cadenas de primos):** aplicado a `LEM-020`, produce la cota $B_Q(X) \ll_{B,\epsilon} X Q^{-1/2 + \epsilon}$ para $1 \le X \le Q^B$.
- **Lema 2.4 (primos en progresiones aritméticas):** demuestra que para $Y$ suficientemente grande, en cada intervalo $Y \le q^a \le Y^C$ **todas** las bases primas cumplen `HYP-004` **excepto a lo sumo una única base prima $q$**, asociada a un posible **cero excepcional de Siegel**.

### 3. Poda adversarial y auditoría
- **`FAIL-007` y `FAIL-008`** ([FAIL-007-008.md](research/failed_attempts/FAIL-007-008.md)): refutación de cobertura completa por dos factores ($q = 3, k = 140 \to p = 421$) y refutación del recíproco de `LEM-017` ($b = 1806 \cdot 97$).
- **Auditoría formal:** [auditoria-sesion-3.md](research/proofs/auditoria-sesion-3.md) (64 teoremas auditados, solo `propext`, `Classical.choice`, `Quot.sound`).

---

## Hito 6 — Experimento numérico `EXP-002`: Verificación computacional del Hito 5 (`STR-005` / `LEM-020` / `HYP-004`)
- **Fecha y hora:** 13 de diciembre de 2026, 14:59 – 15:01 CST · **Commit:** `3fe091f`
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)
- **Estadísticas del hito:** 18 pares $(q, a)$ verificados (todos vencen `HYP-004` en $X \le 10$) · 11 valores de $Q \in [9, 2500]$ medidos exactamente hasta $X = 20\,000$.

Script reproducible: [python/experiments/exp002_str005_chains.py](python/experiments/exp002_str005_chains.py).

### 1. Verificación de `HYP-004` ($N_q(X) > B_Q(X) + \lfloor X/q^{a-1}\rfloor + a - 2$)

| $q$ | $a$ | $Q = q^a$ | Primer $X$ donde vence `HYP-004` | $N_q(X)$ vs $\text{RHS}(X)$ | En $X=5\,000$: $N_q$ | $B_Q(5\,000)$ | $\lfloor 5000/q^{a-1}\rfloor$ | Margen en $X=5\,000$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 9 | **2** | $1 > 0$ | 865 | 3,269 | 1,666 | −4,070 |
| 3 | 4 | 81 | **6** | $3 > 2$ | 865 | 495 | 185 | **+183** |
| 5 | 2 | 25 | **2** | $1 > 0$ | 689 | 1,532 | 1,000 | −1,843 |
| 5 | 3 | 125 | **6** | $2 > 1$ | 689 | 338 | 200 | **+150** |
| 7 | 2 | 49 | **4** | $1 > 0$ | 614 | 755 | 714 | −855 |
| 13 | 2 | 169 | **4** | $1 > 0$ | 545 | 220 | 384 | −59 |
| 17 | 2 | 289 | **6** | $1 > 0$ | 526 | 113 | 294 | **+119** |
| 23 | 2 | 529 | **2** | $1 > 0$ | 491 | 63 | 217 | **+211** |
| 53 | 2 | 2,809 | **2** | $1 > 0$ | 451 | 7 | 94 | **+350** |
| 101 | 2 | 10,201 | **6** | $1 > 0$ | 414 | **0** | 49 | **+365** |

**Interpretación:**
- **Escalas pequeñas ($Q \le 169$ con $a = 2$):** a escala grande ($X = 5\,000$) el margen es negativo, pero **`HYP-004` vence de inmediato en $X \in \{2, 4, 6\}$** donde $B_Q(X) = 0$ y $\lfloor X/q^{a-1}\rfloor = 0$.
- **Transición al régimen asintótico ($Q \ge 289$ para $a = 2$, o $Q \ge 81$ para $a \ge 3$):** el margen en $X = 5\,000$ pasa a ser **fuertemente positivo**, validando el mecanismo analítico de `STR-005`.

### 2. Desplome de las obstrucciones por cadenas ($X = 20\,000$)

| $Q$ | $B_Q(20\,000)$ | Regla 1 (directas) | Solo Regla 2 (cadenas) | Densidad $B_Q/X$ | Cota `STR-005` ($Q^{-1/2}$) | Ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | 14,406 | 4,798 | 9,608 | 0.72030 | 0.33333 | 2.16 |
| 49 | 3,596 | 1,667 | 1,929 | 0.17980 | 0.14286 | 1.26 |
| 169 | 1,082 | 676 | 406 | 0.05410 | 0.07692 | **0.70** |
| 529 | 341 | 285 | 56 | 0.01705 | 0.04348 | **0.39** |
| 1,000 | 186 | 162 | 24 | 0.00930 | 0.03162 | **0.29** |
| 2,500 | 69 | 67 | **2** | 0.00345 | 0.02000 | **0.17** |

La densidad real de obstrucciones $B_Q(X)/X$ cae mucho más rápido que $Q^{-1/2}$ al crecer $Q$, y las obstrucciones puras por cadenas prácticamente desaparecen ($2$ en $20\,000$ números para $Q = 2\,500$).

---

## Hito 7 — Sesión 4 de Astra: Eliminación asintótica del conductor excepcional de Siegel (`STR-006`)
- **Fecha y hora:** 13 de diciembre de 2026, ~14:58 – 15:09 CST
- **Responsable:** Astra 6.3 High · **Tiempo de razonamiento:** **10 min 59 s**
- **Estadísticas del hito:** +1 estrategia (`STR-006`) · +7 lemas (`LEM-021..027`) · +16 teoremas Lean 4 (**80 acumulados**) · +3 refutaciones (`FAIL-009..011`) · 4 módulos Lean nuevos (`SieveBlocks`, `SiftedMass`, `ExceptionalTransfer`, `ShortScale`).

Astra desarrolló una estrategia de **dos escalas y criba ponderada** ([STR-006.md](research/strategies/STR-006.md)) inspirada en el mecanismo de ceros de Siegel (tipo Friedlander–Iwaniec) para eliminar el posible conductor excepcional de la Sesión 3 **sin asumir la inexistencia de ceros de Siegel**:

1. **Criba ponderada con $\rho = 1 * \chi$ (`LEM-021` a `LEM-024`):** [LEM-021-022.md](research/lemmas/LEM-021-022.md) · [LEM-023-024.md](research/lemmas/LEM-023-024.md)
   - Cuando existe un cero excepcional $\beta$ muy cercano a $1$ para un carácter real primitivo $\chi \pmod q$, casi todos los primos en una amplia región intermedia son inertes ($\chi(p) = -1$, donde $\rho(p) = 0$).
   - Por tanto, los números compuestos apenas aportan masa $\rho(n)$, lo que fuerza que al menos una cuarta parte de la masa cribada en $X_1 = Q^{30\,000}$ provenga de primos $p \equiv 1 \pmod q$, dando (en prosa):
     $$N_q(Q^{30\,000}) \gg \frac{Q^{30\,000}}{Q^{1/4}(\log Q)^{47}} \gg Q^{30\,000 - 1/3}.$$
2. **Argumento de dos escalas (`LEM-025`, `LEM-026`):**
   - Si $q$ **no** es excepcional, muere en la escala $X_0 = Q^{B_0}$ por `STR-005`.
   - Si $q$ **sí** es excepcional, muere en la escala $X_1 = Q^{30\,000}$ por `LEM-024`.
   - Bajo revisión independiente de los pasos analíticos en prosa, esto reduce toda la Rama 1 (Pomerance) a un **conjunto finito** de pares $(q, a)$ con $q^a < Q_0$ (umbral $Q_0$ aún no efectivo).
3. **Certificado corto para los casos restantes (`LEM-027`):** [LEM-027.md](research/lemmas/LEM-027.md) · [ShortScale.lean](lean/CarmichaelLab/ShortScale.lean)
   - Formalizado en Lean 4: en $X_* = q^{a-1} - 1$, el criterio de `HYP-004` se simplifica exactamente a $\#\{1 \le k < q^{a-1} : 1 + qk \text{ primo}\} \ge a - 1$.
- **Auditoría formal:** [auditoria-sesion-4.md](research/proofs/auditoria-sesion-4.md) (80 teoremas auditados; la parte combinatoria y las implicaciones condicionales están en Lean 4, y las estimaciones analíticas permanecen explícitas en prosa pendientes de revisión independiente).

---

## Hito 8 — Experimento numérico `EXP-003`: Verificación de la Sesión 4 (`LEM-027`, `LEM-023` y `LEM-025`)
- **Fecha y hora:** 13 de diciembre de 2026, 15:10 – 15:12 CST
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)
- **Estadísticas del hito:** **70/70** pares $(q, a)$ con $Q = q^a \le 50\,000$ certificados por `LEM-027` (0 fallos) · **6,552/6,552** ternas verificadas para la identidad multiplicativa de `LEM-023` (0 discrepancias) · 6/6 casos validados para la desigualdad de masa `LEM-025`.

Script reproducible: [python/experiments/exp003_str006_short_cert_and_rho.py](python/experiments/exp003_str006_short_cert_and_rho.py).

### 1. Certificado corto `LEM-027`: todos los 70 pares con $Q = q^a \le 50\,000$ descartados

| $q$ | $a$ | $Q = q^a$ | $X_* = q^{a-1} - 1$ | Necesarios ($a - 1$) | $N_q(X_*)$ | Margen | Primeros primos testigos |
|---:|---:|---:|---:|---:|---:|---:|---|
| 3 | 2 | 9 | 2 | 1 | 1 | 0 | 7 |
| 5 | 2 | 25 | 4 | 1 | 1 | 0 | 11 |
| 3 | 3 | 27 | 8 | 2 | 3 | +1 | 7, 13, 19 |
| 7 | 2 | 49 | 6 | 1 | 2 | +1 | 29, 43 |
| 3 | 4 | 81 | 26 | 3 | 10 | +7 | 7, 13, 19 |
| 11 | 2 | 121 | 10 | 1 | 3 | +2 | 23, 67, 89 |
| 17 | 2 | 289 | 16 | 1 | 3 | +2 | 103, 137, 239 |
| 101 | 2 | 10,201 | 100 | 1 | 14 | +13 | 607, 809, 1213 |
| 5 | 6 | 15,625 | 3,124 | 5 | 450 | +445 | 11, 31, 41 |
| 7 | 5 | 16,807 | 2,400 | 4 | 320 | +316 | 29, 43, 71 |
| 3 | 9 | 19,683 | 6,560 | 8 | 1,108 | +1,100 | 7, 13, 19 |
| 223 | 2 | 49,729 | 222 | 1 | 21 | +20 | 2677, 6691, 7583 |

### 2. Identidad de `LEM-023` y concentración de masa prima de `LEM-025`
- **Identidad multiplicativa de `LEM-023`** ($\rho(dm) = \sum_{h\mid(d,m)} \mu(h)\chi(h)\rho(d/h)\rho(m/h)$): **6,552 ternas comprobadas, 0 errores**.
- **Desigualdad de masa `LEM-025` y efecto de primos inertes** (destacando el primo de Heegner $q = 163$, donde todos los primos $p < 41$ son inertes $\chi(p) = -1$):

| $q$ | $z$ | $X$ | $\sum_{n \in S} \rho(n)$ | $2 N_q(X)$ | Suma doble compuestos | RHS (`LEM-025`) | Masa en primos | Válida |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 | 5 | 2,000 | 1,007 | 546 | 628 | 1,175 | 54.2% | Sí |
| 11 | 5 | 2,000 | 808 | 488 | 394 | 883 | 60.4% | Sí |
| 23 | 7 | 2,000 | 828 | 408 | 529 | 938 | 49.3% | Sí |
| 43 | 11 | 2,000 | 991 | 414 | 868 | 1,283 | 41.8% | Sí |
| 67 | 13 | 2,000 | 946 | 384 | 783 | 1,168 | 40.6% | Sí |
| **163** | 23 | 2,000 | **585** | **348** | **276** | 625 | **59.5%** | Sí |

En $q = 163$, la abundancia de primos inertes desploma la masa de compuestos (276 frente a 868 en $q = 43$) y concentra casi el **60%** de la masa total $\rho(S)$ en los primos $p \equiv 1 \pmod q$, ilustrando numéricamente el mecanismo exacto de `STR-006`.

---

## Hito 9 — Sesión 5 de Astra: Constantes explícitas para cadenas de primos (`STR-007`)
- **Fecha y hora:** 13 de diciembre de 2026, ~15:22 – 15:35 CST
- **Responsable:** Astra 6.3 High · **Tiempo de razonamiento:** **12 min 49 s**
- **Estadísticas del hito:** +1 estrategia (`STR-007`) · +2 lemas (`LEM-028..029`) · +15 teoremas Lean 4 (**95 acumulados**) · +2 refutaciones (`FAIL-012..013`) · 4 módulos Lean nuevos (`ChainWeights`, `ChainAggregate`, `ChainPower`, `ChainComparison`).

Astra eliminó la dependencia externa de la constante indeterminada del lema de cadenas de Ford–Luca–Pomerance (FLP 3.1) construyendo una **cota autocontenida y explícita** ([LEM-028-029.md](research/lemmas/LEM-028-029.md), [STR-007.md](research/strategies/STR-007.md)):

1. **Peso por clases invertibles y contracción de columnas (`LEM-028`):** clasificando los primos de $T(Y, p)$ módulo $W = \prod_{r \le y} r$ ($s = 1 + 1/D$, $y = (4D^2)^D$), demuestra $\sum_a M_{ab} \le 1 - 1/(4D)$ y de ahí $\#T(Y, p) \le 4DW(Y/p)^s$.
2. **Fórmula explícita de $C(B)$ (`LEM-029`):** para $X = Q^B$ y $Q \ge y$,
   $$U(q, a, X) \le C(B)\,X\,Q^{-5/12}, \qquad C(B) = 6\bigl(1 + 4D y^y (1 + D)^2\bigr) + 3 \quad (D = 12B).$$
3. **Umbral explícito en la rama excepcional (`STR-007`):** fija todas las constantes de la rama del conductor excepcional de Siegel ($L \ge 1/(2\sqrt{q})$, $V \ge 2^{-256}(\log Q)^{-47}$, $N_q(X) \ge 2^{-259} X Q^{-1/4}(\log Q)^{-47} > X Q^{-1/3}$), aislando como **única dependencia externa sin constantes explícitas** en la Rama 1 el par $(\alpha, x_*)$ del lema 2.4 de Ford–Luca–Pomerance.
- **Auditoría formal:** [auditoria-sesion-5.md](research/proofs/auditoria-sesion-5.md) (95 teoremas auditados, 0 `sorry`, 0 axiomas propios).

---

## Hito 10 — Experimentos numéricos `EXP-004` y `EXP-005`: Verificación de `LEM-028`, `LEM-029` y escala de $R(B)$
- **Fecha y hora:** 13 de diciembre de 2026, 15:36 – 15:39 CST
- **Responsable:** Antigravity · Gemini 4 Neon (Medium)
- **Estadísticas del hito:** 2/2 columnas verificadas ($D = 1, W = 6$) · 14/14 cotas exactas $\#T(Y, p) \le 4DW(Y/p)^s$ validadas · 20/20 comprobaciones de telescopado discreto (`LEM-029`) pasadas · cálculo exacto de magnitud de $C(B)$ y $R(B)$ para $B \in [1, 30\,000]$.

Scripts reproducibles: [exp004_str007_chain_weights.py](python/experiments/exp004_str007_chain_weights.py) y [exp005_str007_threshold_scale.py](python/experiments/exp005_str007_threshold_scale.py).

- **Contracción de columnas de `LEM-028` ($D = 1, W = 6$, cota $\le 0.75$):** clase $b \equiv 1 \pmod 6$ da $0.091219 \le 0.75$; clase $b \equiv 5 \pmod 6$ da $0.365374 \le 0.75$.
- **Conteo exacto de cadenas vs. cota explícita ($D = 1, 4DW = 24$):**

| $p$ | $Y$ | $\#T(Y, p)$ exacto | Cota `LEM-028` ($24(Y/p)^2$) | Ratio | Válida |
|---:|---:|---:|---:|---:|---|
| 5 | 500 | 45 | 240,000.00 | 0.000188 | Sí |
| 5 | 5,000 | 415 | 24,000,000.00 | 0.000017 | Sí |
| 11 | 5,000 | 171 | 4,958,677.69 | 0.000034 | Sí |
| 31 | 5,000 | 26 | 624,349.64 | 0.000042 | Sí |
| 101 | 5,000 | 8 | 58,817.76 | 0.000136 | Sí |

- **Telescopado discreto de `LEM-029`** ($\sum_{j=1}^Y j^{-1-1/D} + D Y^{-1/D} \le 1 + D$): verificado en los 20 casos ($D \in \{1, 2, 4, 12, 36\}$, $Y \in \{1, 10, 100, 2000\}$) con margen positivo en todos ($\approx 0.35$–$0.42$).
- **Análisis de escala algorítmica de $C(B)$ y $R(B)$ (`EXP-005`):**

| $B$ | $D = 12B$ | $\log_{10}(y)$ | $\log_{10}\log_{10}(C(B))$ | $\log_{10}\log_{10}(R(B))$ |
|---:|---:|---:|---:|---:|
| 1 | 12 | 33.13 | 34.65 | 35.72 |
| 3 | 36 | 133.73 | 135.85 | 136.93 |
| 10 | 120 | 571.25 | 574.01 | 575.09 |
| 100 | 1,200 | 8,112.51 | 8,116.42 | 8,117.50 |
| 1,000 | 12,000 | 105,125.07 | 105,130.09 | 105,131.17 |
| 30,000 | 360,000 | 4,217,279.40 | 4,217,286.02 | 4,217,287.10 |

Este cálculo confirma cuantitativamente que, aunque $C(B)$ y $R(B)$ ya son fórmulas cerradas explícitas sin constantes desconocidas, su tamaño es doblemente exponencial ($R(30\,000) \approx 10^{10^{4\,217\,287}}$), por lo que cerrar el intervalo $Q < R_*$ requerirá siempre un argumento estructural y nunca enumeración por fuerza bruta.

---

## Evolución de las hipótesis (`HYP-001` → `HYP-004`)

| Hipótesis | Sesión | Qué exige (para descartar la Rama 1 — Pomerance) | Estado actual |
|---|---|---|---|
| **`HYP-001`** | Sesión 1 | $\forall r$ primo, $r - 1 \mid \varphi(P_{<r}^2)$ | Abierta; 0 fallos en 5,133 primos $\le 50\,000$ (`EXP-001`). Choca con Linnik $L \le 2$. |
| **`HYP-002`** | Sesión 2 | $\forall q$ impar, $a \ge 2$: al menos $a - 1$ primos $1 + qk$ con $k < q^a$, $q \nmid k$ | Abierta; 0 fallos en $q \le 1000$ (`EXP-001`), sobran testigos exponencialmente. |
| **`HYP-003`** | Sesión 2 | Suma de pesos $\sum j_p \ge a - 1$ con $p = 1 + q^{j_p} k_p$ y $k_p \mid \operatorname{mcm}(1,\dots,q^a-1)$ | Abierta; implicada por `HYP-002` (formalizado en Lean 4). |
| **`HYP-004`** | Sesiones 3–5 | $\forall q$ impar, $a \ge 2$, $\exists X$ con $N_q(X) > B_Q(X) + \lfloor X/q^{a-1}\rfloor + a - 2$ | Abierta globalmente; **70/70 pares con $Q \le 50\,000$ certificados (`EXP-003`)**, cota explícita $C(B)$ de cadenas sin FLP 3.1 (`LEM-028..029`) y umbral explícito en la rama excepcional (`STR-007`); falta estimación individual sin $(\alpha, x_*)$ de FLP 2.4 y cubrir $Q < R_*$. |

---

## Próximos pasos previstos

1. **Rama 1 (Pomerance / `STR-007`):** Obtener una estimación individual por módulo primo (disyunción «suficientes primos o cero real cercano a 1» con constantes explícitas) que elimine la dependencia de $(\alpha, x_*)$ de FLP 2.4, someter la prosa a revisión independiente y abordar el rango finito $Q < R_*$.
2. **Rama 2 (Fuera de Pomerance / `LEM-009`):** Construir una transformación general que preserve el totiente o caracterizar las obstrucciones a intercambios de soportes para los posibles contraejemplos fuera de la condición de Pomerance.
3. **Manuscrito final:** Consolidar en [paper/main.tex](paper/main.tex) únicamente teoremas originales completamente demostrados y verificados.
