# Auditoría · Sesión 3

**Dictamen.** La parte finita de [LEM-017 a 019](../lemmas/LEM-017-019.md)
y [LEM-020](../lemmas/LEM-020.md) está verificada. La deducción asintótica
de [STR-005](../strategies/STR-005.md) se revisó en prosa con resultados
bibliográficos. Queda fuera del certificado Lean. HYP-004 continúa abierta.
Autorrevisión de Astra, sin revisión independiente ni pretensión de prioridad.

| Módulo | SHA-256 inicial | Control y resultado |
|---|---|---|
| ChainObstruction.lean | F3CCAE36BEEE | Descenso estricto, potencias primas y dos factores coprimos. Verificado |
| ChainCount.lean | 0F5856264609 | Multiplicadores positivos, inyección y recuento de la unión. Verificado |
| ChainCover.lean | A587F52F3CBE | Cadena de longitud cero, extremo primo y cocientes enteros. Verificado |
| ChainApplications.lean | 06E134EBF9E5 | Cota para el factor restante de un contraejemplo general y refutación del recíproco. Verificado |

Los identificadores son prefijos de los hashes de los fuentes antes de posibles
conversiones de fin de línea. Desde `lean/`, `lake build` terminó correctamente
con 6162 tareas. `lake env lean audit_axioms.lean` auditó 64 teoremas, 18 de
esta sesión. Solo se observaron subconjuntos de `propext`, `Classical.choice`
y `Quot.sound`. La inspección de fuentes no detectó pruebas omitidas,
axiomas locales ni `native_decide`. No se importó ningún cálculo de Python.

## Límites de la deducción con literatura

- El lema 3.1 de Ford–Luca–Pomerance cuenta primos terminales. En LEM-020
  se cuenta cada terminal una vez por terna, aunque haya varias cadenas.
  Los términos con origen compuesto se anulan. Se trató aparte la igualdad
  del origen y el límite superior.
- En el lema 2.4 de esa fuente la suma excluye un conductor. Se mantuvo el
  mismo parámetro de escala para todas las bases comparadas. Para un módulo
  primo cada carácter no principal es primitivo. El aporte de potencias
  superiores se resta antes de pasar a un recuento de primos.
- La excepción es como máximo una base por intervalo de potencias prefijado.
  No se concluye que exista ni que sea la misma en intervalos distintos.
  La aplicación de ambos lemas y el paso al límite no se formalizaron.
- La cota inferior en el conductor excluido sigue pendiente. También queda
  la cobertura de escalas pequeñas y la construcción de un compañero
  fuera de la hipótesis de Pomerance. Ningún paso identifica unicidad con
  dicha hipótesis.
