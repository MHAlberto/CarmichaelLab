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
