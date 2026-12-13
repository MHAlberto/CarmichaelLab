# Plan Amplio — PomeranceML Iteración 002 (`ML-EXP-002`)

**Fecha:** 2026-12-13  
**Objetivo:** Escalar el volumen de datos en un factor de $5\times$ (hasta $n = 2.5 \times 10^{13}$ en Dataset B), ampliar la suite de modelos interpretables de 7 a 12 (incluyendo modelado directo de la frontera inferior y variables aritméticas teóricas exactas como $\tau_{\text{even}}(\varphi(n))$), y ejecutar una batería sistemática de **12 mini-propiedades** orientada a refutar conjeturas falsas, aislar leyes de escala exactas y producir lemas demostrables listos para Lean 4.

---

## 1. Expansión de Datos (Meta: $> 8{,}000{,}000$ evaluaciones exactas)

| Dataset | Iteración 001 | Iteración 002 | Justificación matemática |
| :--- | :--- | :--- | :--- |
| **Dataset A** | $1 \le n \le 10^6$ (1M) | $1 \le n \le 5 \times 10^6$ (5M) | Ampliar la estadística de $E(n)=0$, $F(n) \le 2$ y potencias primas. |
| **Dataset B** | $a \le 10^6$ (607,926) | $a \le 5 \times 10^6$ (~3.04M, $n \le 2.5 \times 10^{13}$) | Salto de $25\times$ en magnitud de $n = a^2$ (`LEM-008`). |
| **Dataset C** | 10,000 soportes (3,507 completos) | 25,000 soportes (`max_divisors = 1,000,000`) + **familias adversariales de primos seguros** | Atacar deliberadamente la cola inferior de $F(n)$ con primos $p = 2q+1$ (bajo $\tau(\varphi)$). |

Todos los datasets mantienen aritmética exacta (`BigUint`), checkpoints JSON, conversión a Parquet y validación cruzada independiente contra SymPy.

---

## 2. Expansión de Modelos ML (de 7 a 12 modelos, cero fuga de información)

Split estricto por magnitud creciente en Dataset B ($a \le 2.5\text{M}$ entrenamiento, $2.5\text{M} < a \le 3.75\text{M}$ validación, $3.75\text{M} < a \le 5\text{M}$ prueba en magnitud mayor) + evaluación fuera de distribución (OOD) en Dataset C ampliado.

Se incorpora además la variable teórica exacta:
$$\tau_{\text{even}}(\varphi(n)) = \frac{v_2(\varphi(n))}{v_2(\varphi(n)) + 1}\,\tau(\varphi(n)),$$
que cuenta exactamente los **divisores pares** de $\varphi(n)$ (los únicos candidatos $d$ capaces de producir primos impares $p = d + 1$).

1. **M01 — Regresión lineal (log-log)** (baseline).
2. **M02 — Regresión polinómica grado 2**.
3. **M03 — Árbol de decisión (profundidad 4)** (reglas simbólicas simples).
4. **M04 — Random Forest** (importancias no lineales).
5. **M05 — CatBoost + SHAP** (atribución exacta de features).
6. **M06 — Isolation Forest + Regresión cuantílica lineal (`q05`)**.
7. **M07 — Regresión simbólica (media $\log F$)** con diccionario ampliado (incluyendo $\log\tau_{\text{even}}(\varphi)$).
8. **M08 — HistGradientBoosting Quantile (`q01`, `q05`, `q10`, `q50`)**: mapeo no lineal de la frontera inferior (percentil 1%) sobre millones de casos.
9. **M09 — Red Neuronal MLP (`MLPRegressor`)**: techo predictivo no lineal para medir cuánta señal queda fuera de las fórmulas simbólicas simples.
10. **M10 — Lasso / ElasticNet sobre diccionario aritmético extendido**: selección dispersa L1 para detectar las variables verdaderamente irreducibles.
11. **M11 — Modelo Aditivo Generalizado (`SplineTransformer + Ridge`)**: estima la curva 1D exacta de cada variable aritmética sobre $\log F(n)$.
12. **M12 — Envolvente simbólica inferior (optimización de cota estricta sin violaciones)**: busca la fórmula más simple $g(n)$ tal que $F(a^2) \ge g(n)$ se cumpla en el **100%** de los $>3{,}000{,}000$ casos de Dataset B.

---

## 3. Batería de 12 Mini-Propiedades (`ML-PROP-01` .. `ML-PROP-12`)

1. **P1 — Refutación y rescate de `ML-HYP-002`:** Verificar el contraejemplo teórico $a = 442{,}082$ a $F((ap)^2) \ge F(a^2)+1$ para primos impares grandes, y medir $\Delta_p F(a^2)$ tanto para primos pequeños como grandes.
2. **P2 — Testigo mínimo $G(a^2)$ = primer primo ausente (`ML-RES-001`):** Comprobar si sobrevive al 100% en los ~3.04M casos de Dataset B ($n \le 2.5 \times 10^{13}$).
3. **P3 — Cero testigos externos $E(n) = 0$ (`ML-RES-002`):** Comprobar en $1 \le n \le 5 \times 10^6$ si siguen apareciendo únicamente los 5 productos de primos de Fermat $\{2, 6, 30, 510, 131{,}070\}$.
4. **P4 — Unicidad de $F(n) = 1$ (`ML-HYP-001`):** Verificar $F(n) = 1 \iff n \in \{1, 2, 4\}$ en 8M+ enteros.
5. **P5 — Anatomía de $F(n) = 2$ y mínimo de $F(a^2)$ por $\omega(a)$:** Clasificar todos los casos con $F(a^2) = 2$ hasta $a = 5 \times 10^6$ y tabular $\min F(a^2)$ para $\omega(a) = 1, \dots, 8$.
6. **P6 — Estabilidad asintótica de `ML-HYP-003`:** Medir el ínfimo de $F(a^2)(\log(a^2)+2)/\tau(\varphi(a^2))$ por décadas de magnitud de $a$.
7. **P7 — Efecto exacto de $\tau_{\text{even}}(\varphi(n))$:** Verificar si sustituir $\tau(\varphi)$ por $\tau_{\text{even}}(\varphi)$ elimina la penalización en $\omega(\varphi(n))$ y mejora el ajuste OOD.
8. **P8 — Estancamiento en potencias primas $F(p^k)$:** Determinar si $F(p^{k+1}) = F(p^k)$ ocurre para $k \ge 2$ y listar los primeros estancamientos.
9. **P9 — Primos seguros ($p = 2q+1$) en la cola inferior:** Comprobar si los enteros con menor $F(a^2)$ a $\omega(a)$ fijo están dominados por primos seguros / bajo $\tau(p-1)$.
10. **P10 — Cadena de mini-lemas incondicionales de prefijo primo:** Calcular el mayor prefijo consecutivo de primos donde $r - 1 \mid \varphi((\prod_{\ell < r}\ell)^2)$ fuerza automáticamente $G(n) = r$, y localizar la primera ruptura exacta.
11. **P11 — Violaciones de $F(a^2) \ge \omega(a)$ (`ML-FAIL-001`):** Cuantificar su crecimiento hasta $a = 5 \times 10^6$ y caracterizar la familia exacta de contraejemplos.
12. **P12 — Monotonicidad en $F(pn) - F(n)$ para $n$ poderoso (`ML-LEM-002`):** Verificar en los poderosos hasta $5 \times 10^6$ cuándo la ganancia es estricta ($> 0$) vs. nula ($= 0$).
