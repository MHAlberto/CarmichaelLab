# Sesión 5 · Alcance de la cota explícita

**Dictamen.** Autorrevisión. Los cálculos de [STR-007](../strategies/STR-007.md)
son una propuesta en prosa. La verificación parcial de
[LEM-028 y 029](../lemmas/LEM-028-029.md) se detalla abajo. Pendientes la
revisión independiente y la prueba completa de la estimación analítica.

| Módulo de Lean | Resultados auditados | Alcance |
|---|---:|---|
| [ChainWeights](../../lean/CarmichaelLab/ChainWeights.lean) | 4 | Paso de entrada, masa de cada clase, cota por el máximo, desigualdad algebraica de la columna |
| [ChainAggregate](../../lean/CarmichaelLab/ChainAggregate.lean) | 2 | Suma ponderada del recuento real de obstrucciones usando LEM-020, transferencia desde las columnas |
| [ChainPower](../../lean/CarmichaelLab/ChainPower.lean) | 7 | Propiedades de $n^{-1-1/D}$, telescopado, suma, cola, coprimalidad, corte explícito y transferencia para unidades |
| [ChainComparison](../../lean/CarmichaelLab/ChainComparison.lean) | 2 | Comparación entera y deducción de WinsAt a partir de cotas dadas |

**Límite formal exacto.** El teorema obstruction_power_of_columns recibe
como hipótesis que los primos de $W$ no superan $Q$ y que para
$1\le Y\le X$, en cada clase de llegada invertible,
$(4D+4)\sum_a M_{ab}\le4D+1$. El teorema chainPower_cutoff controla la
suma finita coprima cuando todos los primos hasta $(4D^2)^D$ dividen a $W$.
Falta conectar ambos por el conteo chino del resto y la separación de
factores primos de $d$. También faltan la suma sobre potencias de primo,
el paso a (10), las estimaciones de primos de STR-007 y la cobertura
de los pares restantes. La conclusión de wins_of_chain_cost es condicional.

**Pruebas adversariales.** Se comprobaron raíz sola, suma vacía, unidad
en la cola coprima, multiplicadores con factores repetidos, $d=W$, $D=1$,
$a=2$, borde no entero $\sqrt Q$ y posible igualdad en la comparación
entera. Sin $X>0$ esta última fallaría para $X=U=N=0$.
Los errores de paridad y multiplicidad se recogen en
[FAIL-012 y 013](../failed_attempts/FAIL-012-013.md).
En la criba se usaron el extremo $t=\sqrt x$ para el error relativo,
la contribución de la unidad y la desigualdad $q\le\sqrt Q$ antes
de recuperar el factor $x/q$ en la estimación final.

**Verificación reproducible.** En el directorio lean se ejecutaron
`lake build` y `lake env lean audit_axioms.lean`. Compilación correcta y 95
declaraciones auditadas en total, 15 incorporadas en esta sesión. Solo
aparecieron propext, Classical.choice y Quot.sound. El barrido de los
fuentes propios no encontró declaraciones de axiomas ni usos de sorry,
admit, sorryAx o native_decide. La conjetura general figura como proposición.

**Dependencias.** En el texto local de Ford–Luca–Pomerance citado en STR-006,
las líneas 107–117, 132 y 150–165 recuperadas con clab-search dan la región,
los valores de constantes y el cuantificador existencial del lema 2.4.
No se extrajeron valores numéricos de $\alpha,x_*$. En STR-007 se usa la
hipótesis regular solo para un primo conductor a la vez. El argumento de
cadenas de la sesión 5 prescinde de la constante implícita del lema 3.1.
