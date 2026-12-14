# BITACORA.md — PomeranceML Research Log

## Sesión ML-01 — Construcción, Generación Masiva, Modelado (01–07) y Descubrimientos Iniciales
**Fecha:** 13 de diciembre de 2026 · **Responsable:** Antigravity · Gemini 4 Neon (Medium)

### 1. Resumen cuantitativo
- **Números estudiados:** `1,617,926` configuraciones generadas (`1,611,433` cálculos exactos completos; `6,493` configuraciones extremas de Dataset C marcadas explícitamente como `computation_complete = 0`).
- **Tiempo de generación en Rust (6 núcleos, Rayon):** `40.87 s` totales (`2.83 s` Dataset A + `12.76 s` Dataset B + `25.28 s` Dataset C).
- **Validación independiente contra SymPy:** `360/360` coincidencias exactas (`0` discrepancias).
- **Tiempo de entrenamiento de los 7 modelos ML + SHAP + regresión simbólica:** `51.79 s`.
- **Notebooks ejecutados:** 12/12 (`ML/notebooks/01_dataset_validation.ipynb` a `12_mathematical_findings.ipynb`).
- **Manuscrito científico:** `ML/paper/main.tex` compilado a `ML/paper/main.pdf`.

### 2. Descubrimientos, refutaciones y entrega a Astra
- **Lemas con demostración matemática (`ML-LEM-001`, `ML-LEM-002`):** monotonía de $W(a^2)$ al añadir primos ($W(a^2)\setminus\{p\} \subseteq W((ap)^2)$) y monotonía exacta al aumentar exponentes en números poderosos ($W(n) \subseteq W(pn)$). Listos para formalización en Lean 4 por Astra.
- **Hallazgos experimentales (`ML-RES-001`..`005`):**
  - $G(a^2) = \text{first\_missing\_prime}(a)$ en el **100.00%** de los 607,926 enteros de Dataset B.
  - Los únicos 5 enteros $n \le 10^6$ con $E(n) = 0$ son los productos de primos de Fermat consecutivos: $2, 6, 30, 510, 131\,070$.
  - Ley simbólica de 4 parámetros extrapola $20\times$ fuera de distribución a Dataset C con $R^2 = 0.9945$ ($R^2_{\log} = 0.9898$), revelando el rol dominante de $\log\tau(\varphi(n))$ y la corrección negativa de $\omega(\varphi(n))$.
- **Hipótesis refutadas (`ML-FAIL-001`, `ML-FAIL-002`):** $F(a^2) \ge \omega(a)$ refutada (10 contraejemplos, menor $a = 442\,082$); monotonía al multiplicar por $p = 2$ refutada (754 descensos de $-1$, menor $a = 17$).
- **Hipótesis abiertas para Astra (`ML-HYP-001`..`003`):** $F(n) = 1 \iff n \in \{1, 2, 4\}$; $F((ap)^2) \ge F(a^2) + 1$ para todo primo impar $p \nmid a$ (0 fallos en 102,600 pares); cota inferior lineal en $\tau(\varphi(a^2))/(\log(a^2)+2)$.

---

## Sesión ML-02 — Expansión $5\times$ ($8.04\text{M}$ filas), Suite de 12 Modelos, Envolvente LP y 12 Mini-Propiedades (`ML-EXP-002`)
**Fecha:** 13 de diciembre de 2026 · **Responsable:** Antigravity · Gemini 4 Neon (Medium)

### 1. Resumen cuantitativo
- **Números estudiados:** `8,046,904` evaluaciones exactas completas (`5,000,000` Dataset A; `3,039,633` Dataset B hasta $n = 2.5 \times 10^{13}$; `7,271` completos de 25,000 soportes en Dataset C v2 con familias adversariales `safe_prime_adv` y `low_mod12_adv`).
- **Tiempo de generación en Rust (reanudado por checkpoints):** `2m 26s` totales (`13.08 s` A + `98.23 s` B + `33.94 s` C v2).
- **Validación independiente contra SymPy:** `600/600` coincidencias exactas (`0` discrepancias).
- **Batería de 12 mini-propiedades (`mini_properties_v2.py`):** `5.47 s`.
- **Suite de 12 modelos ML + optimizador LP de envolvente inferior (`train_models_v2.py`):** `82.29 s`.
- **Notebook adicional ejecutado:** `ML/notebooks/13_iteration_002_expanded.ipynb`.

### 2. Hallazgos clave, refutaciones y nuevos lemas demostrados
- **Dos nuevos lemas con demostración matemática:**
  - **`ML-LEM-003`:** Verificación exacta del cierre de prefijo primo $(r-1) \mid \varphi((\prod_{\ell < r}\ell)^2)$ para todos los $9{,}592$ primos $r < 100{,}000$ ($0$ rupturas $\implies$ todo entero de Pomerance supera $10^{86{,}585}$).
  - **`ML-LEM-004`:** Demostración rigurosa de que $E(2 \prod_{i=0}^k F_i) = 0$ para los 5 primos de Fermat ($k \in \{-1,0,1,2,3,4\}$, verificado en $n_4 = 8{,}589{,}934{,}590$).
- **Refutación crítica (`ML-FAIL-003`):** Se refutó la versión irrestricta de `ML-HYP-002` ($F((ap)^2) \ge F(a^2) + 1$ para primo impar): aparecen estancamientos ($\Delta = 0$) en $p = 4703$ ($a = 94 \to 442{,}082$, $F = 2 \to 2$) e incluso en $p = 5$ ($a = 642{,}001 = 401 \cdot 1601$, $F = 27 \to 27$). Sin embargo, en **2,530,000+ pares** de inserción de primos impares hubo **0 descensos** ($\Delta < 0$), lo que refina la hipótesis a **`ML-HYP-002b`** ($F((ap)^2) \ge F(a^2)$ para todo impar $p \nmid a$, y $+1$ estricto para $p = 3$ en 759,910 pares).
- **Envolvente inferior simbólica exacta (`M12`):** Mediante programación lineal sobre la cáscara inferior de los 3.04M registros de Dataset B se obtuvo
  $$F(n) \;\ge\; 6.2886 \cdot \frac{\tau_{\text{even}}(\varphi(n))^{1.3924}}{(\log n + 1)^{2.1141}},$$
  con **0 violaciones en los 3,039,633 registros de Dataset B** y **0 violaciones en los 7,271 soportes OOD + adversariales de Dataset C v2**.
- **Validación del mecanismo de paridad y techo predictivo:** Sustituir $\log\tau(\varphi)$ por $\log\tau_{\text{even}}(\varphi)$ anula el coeficiente de $\omega(\varphi)$ (`-0.0989` $\to$ `+0.0064`). La red neuronal MLP (`M09`) alcanza $R^2_{\log} = 0.9852$ in-distribution (a solo $+0.0096$ de la ley simbólica de 4 términos), pero colapsa en OOD ($0.2259$), mientras la ley simbólica logra OOD $R^2 = 0.9884$.
- **Supervivencia al 100% de `ML-RES-001` y `ML-HYP-001`:** $G(a^2) = \text{first\_missing\_prime}(a)$ en **3,046,904 / 3,046,904** casos (B + C v2); $F(n) = 1 \iff n \in \{1,2,4\}$ en los 8,046,904 registros.

---

## Sesión ML-03 — Estructuras Aritméticas, Cadenas Constructivas, Prachar, Bernoulli y Refutación por Cadenas de Cunningham (`ML-EXP-003`)
**Fecha:** 13 de diciembre de 2026 · **Responsable:** Antigravity · Gemini 4 Neon (High)

### 1. Literatura e higiene epistemológica
- Se descargaron, verificaron por SHA-256 e indexaron **7 nuevos artículos obligatorios** (total del repositorio: **25 artículos indexados / 16 PDFs OA**), incluyendo `prachar1955`, `ford2014`, `pomerance_wagstaff2021`, `barthel_muller2022`, `fan_pomerance2024`, `fan2024` y `fan_pollack2025`.
- Se clasificaron rigurosamente todos los hallazgos en [LITERATURE_REVIEW.md](LITERATURE_REVIEW.md) y [REDISCOVERIES.md](REDISCOVERIES.md): se acreditó `ML-RES-001` a la conjetura de divisibilidad de Pomerance (1974), la clausura de Pratt a Ford (2014), $\omega^*$ a Prachar (1955) / Fan–Pomerance (2024) y $D_{2k}$ a Pomerance–Wagstaff (2021).

### 2. Nuevos lemas demostrados (`ML-LEM-005`..`009`) y experimentos `EXP-003-A..F`
- **Motores exactos ejecutados:** `ML/rust/src/bin/exp003.rs` (`19.85 s`) + `ML/python/analysis/exp003_def.py` (`16.51 s`).
- **Refutación clave (`ML-FAIL-004`):** La búsqueda dirigida de absorciones de testigos impares $p \in W(a^2)$ (`EXP-003-B`, `5,861,630` pares, `3,996,745` completos) **refutó** la monotonía no decreciente general para primos impares con **29 contraejemplos exactos** (verificados en SymPy), revelando el mecanismo de **absorción por cadenas de Cunningham** ($q \mapsto 2q+1$): $a = 2693, p = 5387$ ($F: 4 \to 3$, $\Delta = -1$); $a = 2878, p = 2879$ ($F: 3 \to 2$, $\Delta = -1$). Sin embargo, $p_0 = 3$ mantiene **0 descensos y 0 estancamientos** (`ML-HYP-002c`) y por `ML-LEM-008` **basta por sí solo** para descartar enteros de Pomerance.
- **Cinco nuevos lemas demostrados en [NEW_LEMMAS.md](NEW_LEMMAS.md):** `ML-LEM-005` (invarianza al orden de $C_k = T(S_0 \cup P_k)\setminus S_0$), `ML-LEM-006` (cota de valuación $2v_q(p-1) \le v_q(\varphi(a_*^2))$ que afila `LEM-016` de Astra sobre $S_*$), `ML-LEM-007` (criterio exacto de cero nacimientos $D_{\mathrm{new}}(a_*/p, p)$), `ML-LEM-008` (suficiencia de un único primo fijo $p_0 \in S_3$) y `ML-LEM-009` (reducción a fibras de denominadores de Bernoulli $a \in \mathcal{D} \land \varphi(a^2) \in S_{\lambda(a)}$).
- **Cribado estructural ($99.935\%$ de reducción):** Solo `1,981` de los `3,039,633` enteros libres de cuadrados $a \le 5\times 10^6$ satisfacen simultáneamente la clausura de Pratt y `ML-LEM-006(4)` ($\min F = 3$; $\ge 17$ para $\omega \ge 4$).
- **Auditoría de redondeo de `M12`:** Se detectaron y corrigieron `2` violaciones por redondeo ingenuo a 4 decimales; tanto la versión conservadora (`C = 6.28, b1 = 1.3924, b2 = -2.1142`) como la envolvente racional (`4/3, -2`) registran **0 violaciones** en Dataset B y Dataset C v2 (estrictamente clasificadas como observaciones finitas, no desigualdades demostradas).

---

## Sesión ML-03b — Corrección de Bugs tras la Auditoría de Astra (Sesión 6)
**Fecha:** 13 de diciembre de 2026 · **Responsable:** Antigravity · Gemini 4 Neon (High)

Tras la revisión formal de Astra (`research/proofs/auditoria-sesion-6.md`, **24 teoremas nuevos en Lean 4 $\implies$ 119 auditados**), se corrigieron todos los bugs y erratas detectados:
1. **Bug del marcador compuesto `100_000` en Dataset C (`ML/rust/src/dataset.rs`):** Se eliminó `.min(100_000)` en `greedy_closure`, seleccionando únicamente el mayor testigo primo real $\le 100\,000$ y añadiendo una aserción de primalidad en cada soporte. Se regeneró Dataset C (`25,000` filas, `7,259` completas) con **`0` errores estructurales** y `200/200` coincidencias exactas con SymPy.
2. **Solapamiento OOD en Dataset C (`train_models_v2.py`):** Se filtraron los `2,448` soportes compartidos con Dataset B, evaluando OOD estrictamente sobre los **`4,811` soportes inéditos**. La ley simbólica de 4 términos mantiene **OOD $R^2 = 0.9881$** ($R^2_{\log} = 0.9771$), mientras la red neuronal MLP cae a $R^2_{\log} = 0.0716$.
3. **Admisibilidad asintótica de `M12` (`ML-FAIL-007`):** Siguiendo la refutación asintótica de Astra (`FAIL-016`, $F(n) \le \tau(\varphi(n))$), se restringió el exponente de $\tau_{\mathrm{even}}(\varphi)$ a $\beta \le 1$, obteniendo $F(n) \ge 3.3686\,\tau_{\mathrm{even}}(\varphi(n))/(\log n + 1)^{1.3964}$ con `0` violaciones en Dataset B (`3,039,633`) y `0` en OOD disjunto (`4,811`).
4. **Sincronización con Lean 4:** Se registraron las refutaciones formales `ML-FAIL-005` (`MLDrop.lean`, $a = 617\,525\,530\,797\,314$), `ML-FAIL-006` (`MLFermat.lean`, $n = 17\,179\,869\,180$) y `ML-FAIL-007`, los teoremas formales `LEM-036`/`LEM-037` y la nueva dirección prioritaria **`HYP-005`** (`STR-008`), además de corregir $M(S_3) = 1\,572\,480$ en `CONSTRUCTIVE_CHAINS.md` y $F(3^2) = 2$ en `EXPERIMENT_003.md`.
