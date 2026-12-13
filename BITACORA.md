# Bitácora de Investigación — CarmichaelLab

Registro cronológico y explicativo de la construcción del entorno científico **CarmichaelLab**, las sesiones de investigación matemática de **Astra**, las formalizaciones en **Lean 4** y los experimentos computacionales realizados sobre la **conjetura de Carmichael para la función totiente de Euler**.

> **Estado actual de la conjetura:** **ABIERTA**  
> **Teoremas auditados en Lean 4:** 64 (0 `sorry`, 0 `admit`, 0 axiomas propios)  
> **Experimentos reproducibles registrados:** 2 (`EXP-001`, `EXP-002`)  
> **Última actualización:** 13 de diciembre de 2026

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

## Índice cronológico

1. [Hito 0 — Infraestructura científica y publicación inicial](#hito-0--infraestructura-científica-y-publicación-inicial)
2. [Hito 1 — Protocolo de investigación y diseño del prompt para Astra](#hito-1--protocolo-de-investigación-y-diseño-del-prompt-para-astra)
3. [Hito 2 — Sesión 1 de Astra: Soportes, barrera de Pomerance y `HYP-001`](#hito-2--sesión-1-de-astra-soportes-barrera-de-pomerance-y-hyp-001)
4. [Hito 3 — Sesión 2 de Astra: Menor no-divisor $Q = q^a$, `HYP-002` y `HYP-003`](#hito-3--sesión-2-de-astra-menor-no-divisor-q--qa-hyp-002-y-hyp-003)
5. [Hito 4 — Experimento numérico `EXP-001`: Exploración de `HYP-001`, `HYP-002` y `HYP-003`](#hito-4--experimento-numérico-exp-001-exploración-de-hyp-001-hyp-002-y-hyp-003)
6. [Hito 5 — Sesión 3 de Astra: Cadenas de primos (`STR-005`), `HYP-004` y módulo excepcional de Siegel](#hito-5--sesión-3-de-astra-cadenas-de-primos-str-005-hyp-004-y-módulo-excepcional-de-siegel)
7. [Hito 6 — Experimento numérico `EXP-002`: Verificación computacional del Hito 5 (`STR-005` / `LEM-020` / `HYP-004`)](#hito-6--experimento-numérico-exp-002-verificación-computacional-del-hito-5-str-005--lem-020--hyp-004)
8. [Evolución de las hipótesis (`HYP-001` → `HYP-004`)](#evolución-de-las-hipótesis-hyp-001--hyp-004)
9. [Próximos pasos previstos](#próximos-pasos-previstos)

---

## Hito 0 — Infraestructura científica y publicación inicial
**Fecha:** 13 de diciembre de 2026 · **Commit:** `f1025ab`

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
**Fecha:** 13 de diciembre de 2026

Se estableció el marco permanente de rigor epistémico y optimización de contexto para **Astra** (investigador principal):
- [AGENTS.md](AGENTS.md) y [ASTRA_START.md](ASTRA_START.md): lectura compacta inicial (`PROBLEM.md`, `STATE.md`, `KNOWLEDGE_INDEX.md`, `FAILED_STRATEGIES.md`), consultas selectivas con `clab-search`, filtro obligatorio de la Barrera de Pomerance, refutación adversarial de cada lema y verificación obligatoria en Lean 4 sin `sorry` ni axiomas propios.

---

## Hito 2 — Sesión 1 de Astra: Soportes, barrera de Pomerance y `HYP-001`
**Fecha:** 13 de diciembre de 2026 · **Commit:** `b78990e`

En su primera sesión, Astra mapeó tres líneas de ataque ([STR-001-003.md](research/strategies/STR-001-003.md)), formalizó **29 teoremas nuevos en Lean 4** y documentó **4 refutaciones adversariales** ([FAIL-001-004.md](research/failed_attempts/FAIL-001-004.md)).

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
**Fecha:** 13 de diciembre de 2026 · **Commit:** `b78990e`

Al comprobar que `HYP-001` imponía un techo demasiado exigente (primos $< 2q^2$, equivalente a un exponente de Linnik $\le 2$), Astra realizó un **cambio de variable** decisivo ([STR-004.md](research/strategies/STR-004.md)): en lugar del primer primo ausente de $n$, fijó **el menor entero positivo $Q$ que no divide a $\varphi(n)$**.

Se añadieron **16 teoremas nuevos en Lean 4** (**46 acumulados**):
- **`LEM-011`** ([Deficit.lean](lean/CarmichaelLab/Deficit.lean)): el subcaso $r = 2q^2 + 1$ de `HYP-001` se cierra módulo 3 (solo $q = 3$ produce primo, $r = 19$, testigo $7$).
- **`LEM-012` y `LEM-013`** ([LEM-011-014.md](research/lemmas/LEM-011-014.md) · [Dyadic.lean](lean/CarmichaelLab/Dyadic.lean) · [Progressions.lean](lean/CarmichaelLab/Progressions.lean)): bajo Pomerance, necesariamente **$Q = q^a$ con $q$ primo impar y $a \ge 2$** (la base $2$ queda excluida en Lean 4 mediante el Postulado de Bertrand).
- **`LEM-014` → `HYP-002`**: en el rango $1 \le k < q^a$ ($q \nmid k$), a lo sumo puede haber $a - 2$ primos de la forma $p = 1 + qk$.
- **`LEM-015`** ([FAIL-005-006.md](research/failed_attempts/FAIL-005-006.md) · [Multipliers.lean](lean/CarmichaelLab/Multipliers.lean)): demostrado en Lean 4 que ninguna lista finita fija de multiplicadores $k$ sirve para todos los primos $q$; el multiplicador debe depender de $q$.
- **`LEM-016` → `HYP-003`** ([LEM-016.md](research/lemmas/LEM-016.md) · [Weighted.lean](lean/CarmichaelLab/Weighted.lean)): extiende los cofactores permitidos a todo $k \mid \operatorname{mcm}(1, \dots, q^a - 1)$ y pondera primos $p = 1 + q^j k$ con peso $j$. Formalizada en Lean 4 la cadena `HYP-002` $\Rightarrow$ `HYP-003` $\Rightarrow$ inexistencia de enteros de Pomerance.
- **Auditoría formal:** [auditoria-sesion-2.md](research/proofs/auditoria-sesion-2.md).

---

## Hito 4 — Experimento numérico `EXP-001`: Exploración de `HYP-001`, `HYP-002` y `HYP-003`
**Fecha:** 13 de diciembre de 2026 · **Commit:** `28e852e`

Script reproducible: [python/experiments/exp001_hyp003_explorer.py](python/experiments/exp001_hyp003_explorer.py).

- **`HYP-002` ($a = 2$, los 167 primos impares $q \le 1000$):** **0 fallos**. El peor caso fue $q = 521$, con techo $k < 271\,441$, pero el primer testigo apareció ya en $k = 32$ ($p = 16\,673$, apenas el $0.01\%$ del techo).
- **Exponentes superiores ($a = 2, 3, 4$):** los testigos crecen exponencialmente frente a los $a - 1$ necesarios (para $q = 13, a = 4$ se necesitan $3$ y existen $2\,443$ solo en `HYP-002`).
- **`HYP-003`:** confirmados múltiples cofactores válidos más allá de $q^2$ en $\mathcal{C}_{q^2}$ (p. ej., para $q = 3$: $k = 10, 14, 20$; para $q = 7$: $k = 54, 60, 66$).
- **`HYP-001` (5,133 primos $r \le 50\,000$):** **0 fallos**.

---

## Hito 5 — Sesión 3 de Astra: Cadenas de primos (`STR-005`), `HYP-004` y módulo excepcional de Siegel
**Fecha:** 13 de diciembre de 2026 · **Commit:** `1f11ac7`

En lugar de construir cofactores «suaves» manualmente, Astra dio la vuelta al enfoque en [STR-005.md](research/strategies/STR-005.md): contó **todos** los primos $p = 1 + qk$ hasta $X$ ($N_q(X)$) y acotó cuántos enteros $k \le X$ pueden **fallar** en dividir a $\varphi(n)$ mediante **cadenas de primos** ($p_0 \to p_1 \to \dots \to t$ con $p_i \mid p_{i+1} - 1$).

### 1. Parte combinatoria formalizada en Lean 4 (+18 teoremas; 64 acumulados)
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
**Fecha:** 13 de diciembre de 2026

Para verificar de forma concreta la desigualdad exacta del Hito 5 y entender dónde funciona el régimen pequeño frente al régimen asintótico de `STR-005`, se implementó el algoritmo exacto de programación dinámica para $E_Q(k)$ y $B_Q(X)$ en [python/experiments/exp002_str005_chains.py](python/experiments/exp002_str005_chains.py).

### 1. Verificación de `HYP-004` ($N_q(X) > B_Q(X) + \lfloor X/q^{a-1}\rfloor + a - 2$)
Todos los 18 pares $(q, a)$ probados quedaron descartados inmediatamente:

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
Desglose exacto de $B_Q(20\,000)$ entre **Regla 1** (potencia prima directa $r^e \ge Q$) y **Regla 2 pura** (cadenas de primos como $17 \to 16 = 2^4 \ge 9$, $19 \to 18 = 2\cdot 3^2 \ge 9$, $37 \to 36$):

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

## Evolución de las hipótesis (`HYP-001` → `HYP-004`)

| Hipótesis | Sesión | Qué exige (para descartar la Rama 1 — Pomerance) | Estado actual |
|---|---|---|---|
| **`HYP-001`** | Sesión 1 | $\forall r$ primo, $r - 1 \mid \varphi(P_{<r}^2)$ | Abierta; 0 fallos en 5,133 primos $\le 50\,000$ (`EXP-001`). Choca con Linnik $L \le 2$. |
| **`HYP-002`** | Sesión 2 | $\forall q$ impar, $a \ge 2$: al menos $a - 1$ primos $1 + qk$ con $k < q^a$, $q \nmid k$ | Abierta; 0 fallos en $q \le 1000$ (`EXP-001`), sobran testigos exponencialmente. |
| **`HYP-003`** | Sesión 2 | Suma de pesos $\sum j_p \ge a - 1$ con $p = 1 + q^{j_p} k_p$ y $k_p \mid \operatorname{mcm}(1,\dots,q^a-1)$ | Abierta; implicada por `HYP-002` (formalizado en Lean 4). |
| **`HYP-004`** | Sesión 3 | $\forall q$ impar, $a \ge 2$, $\exists X$ con $N_q(X) > B_Q(X) + \lfloor X/q^{a-1}\rfloor + a - 2$ | Abierta; verificada en todos los pares probados (`EXP-002`) y demostrada en prosa para casi todo $q$ grande salvo a lo sumo un posible módulo excepcional de Siegel (`STR-005`). |

---

## Próximos pasos previstos

1. **Rama 1 (Pomerance / `STR-005`):** Investigar cómo eliminar el posible módulo excepcional de Siegel sin asumir la inexistencia de ceros de Siegel (basta $N_q(Q^B) \gg Q^{B-1/3}$ con $B \ge 1$ fijo), acotar de forma efectiva las escalas pequeñas y someter la parte analítica a revisión independiente.
2. **Rama 2 (Fuera de Pomerance / `LEM-009`):** Construir una transformación general que preserve el totiente o caracterizar las obstrucciones a intercambios de soportes para los posibles contraejemplos fuera de la condición de Pomerance.
3. **Manuscrito final:** Consolidar en [paper/main.tex](paper/main.tex) únicamente teoremas originales completamente demostrados y verificados.
