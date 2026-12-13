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
