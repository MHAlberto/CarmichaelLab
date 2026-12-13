# Sesión 2 · Verificación de LEM-011 a 016

**Dictamen.** Los lemas se demostraron bajo sus hipótesis. HYP-001, HYP-002,
HYP-003 y la conjetura de Carmichael siguen abiertas en esta investigación.
Autorrevisión de Astra, sin arbitraje independiente ni reivindicación de prioridad.

| Módulo y prefijo SHA-256 | Obligación revisada | Resultado |
|---|---|---|
| Deficit · 91BC2F5CA7C5 | LEM-011 y 012, cierre de T bajo unicidad y de M bajo Pomerance, inclusión de los factores forzados | Verificado |
| Dyadic · 7E9702941DEF | Factor inicial 2 y un primo impar distinto por intervalo de Bertrand | Verificado |
| Progressions · E94A6F1B1870 | LEM-013 y 014, exclusión de 2 y recuento sin duplicados | Verificado |
| Multipliers · 5C8F03015A2E | LEM-015, elección de la base antes del multiplicador y del exponente | Verificado |
| Weighted · 40456CD6DE56 | LEM-016, producto de potencias, paso de HYP-002 a HYP-003 y consecuencia condicional | Verificado |

Los hashes identifican los fuentes Lean antes de posibles conversiones de fin de línea.
Se usó Mathlib para el criterio de divisibilidad por potencias primas,
el postulado de Bertrand y la existencia de primos arbitrariamente grandes
congruentes con 1 módulo un entero positivo. Las dependencias concretas son
`Nat.dvd_iff_prime_pow_dvd_dvd`, `Nat.exists_prime_lt_and_le_two_mul`
y `Nat.exists_prime_gt_modEq_one`. No hay cómputos externos necesarios.

Se conservó exactamente la declaración de `CarmichaelConjecture` y se
sustituyó el import global de Mathlib por `Mathlib.Data.Nat.Totient`.
El chequeo con `lake env lean audit_axioms.lean` cubre los 16 teoremas nuevos
y los 30 previamente auditados. Las únicas dependencias axiomáticas observadas
son `propext`, `Classical.choice` y `Quot.sound`. El enunciado de Carmichael
solo se comprueba como proposición.

Los casos límite y las pruebas están en [LEM-011 a 014](../lemmas/LEM-011-014.md),
[LEM-015](../failed_attempts/FAIL-005-006.md) y [LEM-016](../lemmas/LEM-016.md).
La brecha se detalla en [STR-004](../strategies/STR-004.md). La versión ponderada
de la hipótesis necesita testigos para **cada** base impar prima y cada exponente
desde 2. También queda por tratar una fibra unitaria que no satisfaga Pomerance.
