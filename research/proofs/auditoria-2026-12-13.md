# Auditoría de LEM-005 a LEM-010 · 13 de diciembre de 2026

**Dictamen para los lemas enunciados** — Demostrados con las hipótesis indicadas.
Autorrevisión de Astra, sin revisión independiente. La conjetura de Carmichael sigue abierta.

Se revisaron los enunciados precisos de [LEM-005 a 008](../lemmas/LEM-005-008.md),
[LEM-009](../lemmas/LEM-009.md) y [LEM-010](../lemmas/LEM-010.md). Los objetos son
naturales positivos y soportes finitos de primos. Las definiciones Lean de
contraejemplo y condición de Pomerance proceden de `lean/CarmichaelLab/Definitions.lean`.
La conjetura en `Conjecture.lean` es una proposición definida.

| Obligación | Dependencias y control decisivo | Resultado Lean |
|---|---|---|
| Descenso estricto | Euler, cancelación positiva, $p\parallel n$, soporte del predecesor | Aprobada · `lost_prime`, `descent_iff`, `eq_of_same_support` |
| Inserción exacta | $p\nmid n$, sin bajas, incluir $p=2$ | Aprobada · `insertion_iff`, `forced_square`, `closed_rad_of_counterexample` |
| Suficiencia de Pomerance | Inclusión de soportes y descenso, sin asumir unicidad | Aprobada · `pom_unique` |
| Equivalencia existencial | $R_n^2\mid n$ solo bajo $P$ en la ida. La vuelta toma $a^2$ | Aprobada · `pom_iff_closed_square` |
| Intercambio | Ambas direcciones, soporte reconstruido, divisibilidad de los factores perdidos | Aprobada · `support_exchange_iff`, `lost_factor_dvd`, `lost_repeated_prime` |
| Primer ausente | Mínimo entre primos ausentes, producto con índice estricto, caso vacío | Aprobada · `pom_first_gap`, `no_pom_of_primorial_test` |
| Separación de cierres | Descomposición de todos los divisores de 1806 y sustitución explícita | Aprobada · `weak_closure_1806`, `mixed_1806` |

**Dependencias.** Fórmula de Euler, divisibilidad monótona de $\varphi$,
aritmética de primos, productos finitos y existencia de primos arbitrariamente
grandes vienen de Mathlib. El resto se demuestra en los módulos del proyecto.
Los ejemplos de SymPy son ilustrativos. No hay un cálculo externo del que dependa
un lema. El fallo del cierre débil figura en [FAIL-003](../failed_attempts/FAIL-001-004.md).
El sentido condicional de LEM-010 tiene HYP-001 como premisa explícita.

**Verificación.** Desde `lean/` se ejecutaron `lake build` y `lake env lean audit_axioms.lean`.
Los 29 teoremas públicos añadidos y el resultado previo sobre 4 dependen solo
de `propext`, `Classical.choice` y `Quot.sound`. La búsqueda en los fuentes Lean
del proyecto no detectó pruebas omitidas, axiomas propios ni uso de `native_decide`.
Hubo avisos de compatibilidad de imports con el sistema de módulos.
Prefijos SHA-256 de los fuentes Lean revisados, antes de conversiones de fin de línea.

| Archivo | SHA-256 inicial |
|---|---|
| Support.lean | 45B157E8EC5D |
| Closure.lean | E683AC970D1A |
| ClosureExample.lean | 3985CBA75B3C |
| Exchange.lean | 6EDBDA00DC05 |
| FirstGap.lean | D2252B94E8A8 |

**Brecha.** HYP-001 sigue sin demostración. Probarla eliminaría $P$.
Seguiría faltando demostrar que fuera de $P$ siempre existe otro soporte
que pase LEM-009. El primer ensayo propuesto en [STR-002](../strategies/STR-001-003.md)
estudia el déficit de una copia de $q$ cuando $r=2q^2+1$ es primo.
