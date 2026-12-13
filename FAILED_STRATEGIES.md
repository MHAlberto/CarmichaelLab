# FAILED_STRATEGIES.md — Index of Discarded / Refuted Approaches

Record every refuted proof strategy (`FAIL-xxx`) here with a 2-line summary and link to `research/failed_attempts/` so Astra never repeats dead ends.

## Historical Pitfalls (Pre-seeded from Literature)

- **`FAIL-HIST-001` — Naive prime-replacement without handling $4 \mid n$ collision (`carmichael1907`)**: Replacing a prime factor $p$ by $q$ fails when every candidate prime $q = 1 + \varphi(d)$ already divides $n$.
- **`FAIL-HIST-002` — Finite forced-divisor expansion (`carmichael1922` → `ford1998`)**: Iterating Klee's forced-divisor rules raises lower bounds ($10^{37} \to 10^{10^{10}}$) but cannot terminate in a contradiction without a general theorem guaranteeing an unbounded supply of primes $p \equiv 1 \pmod d$ not dividing $n$.
- **`FAIL-HIST-003` — Arguments ignoring the Pomerance Barrier (`pomerance1974`)**: Any strategy that does not rule out integers satisfying $(p-1) \mid \varphi(n) \implies p^2 \mid n$ cannot prove Carmichael's conjecture.

## Astra Research Attempts

- [FAIL-001](research/failed_attempts/FAIL-001-004.md#fail-001--admisibilidad-individual). $p-1\mid\varphi(n)$ no garantiza un compañero múltiplo de $p$.
  Para $n=36,p=5$ se exigiría un totiente impar igual a 3 o un múltiplo de 20.
- [FAIL-002](research/failed_attempts/FAIL-001-004.md#fail-002--valuación-de-un-primo-simple). $p\parallel n$ no excluye $p\mid\varphi(n)$.
  En $21$ el factor $7-1$ aporta 3. Se precisó TEC-003.
- [FAIL-003](research/failed_attempts/FAIL-001-004.md#fail-003--cierre-por-predecesores-libres-de-cuadrados). El cierre por $p-1\mid a$ puede ser finito.
  $a=1806$ lo certifica en Lean. Para $a^2$ sí hay un intercambio mixto.
- [FAIL-004](research/failed_attempts/FAIL-001-004.md#fail-004--balance-sin-verificación-de-soporte). Un cociente entero no basta en LEM-009.
  Para $n=36$ y soporte $\{2,5\}$, el cociente 3 reintroduce el primo eliminado.
- [FAIL-005](research/failed_attempts/FAIL-005-006.md). Dos divisores menores que la primera falta no siempre tienen producto divisor.
  El argumento de LEM-014 necesita $q\nmid k$ o un control separado de la valuación.
- [FAIL-006](research/failed_attempts/FAIL-005-006.md). Ninguna lista fija de multiplicadores cubre las bases primas de HYP-002.
  LEM-015 descarta incluso el uso simultáneo de todos los exponentes positivos.
- [FAIL-007](research/failed_attempts/FAIL-007-008.md). Dos factores menores que $Q$ no agotan los cofactores de HYP-003.
  Para $Q=9$, $d=140$ da el primo 421. La existencia de algún testigo de dos factores sigue abierta.
- [FAIL-008](research/failed_attempts/FAIL-007-008.md). La obstrucción recursiva no implica que el entero no divida a $b$.
  Lean certifica el contraejemplo $b=1806\cdot97$, $Q=4$, $k=97$ bajo el cierre básico.
- [FAIL-009](research/failed_attempts/FAIL-009-011.md). Tomar $\lambda$ pequeño no controla $\lambda/\alpha(\lambda)$.
  STR-006 fija la escala de criba antes de elegir la de detección.
- [FAIL-010](research/failed_attempts/FAIL-009-011.md). El producto de cotas inferiores de criba con signo puede fallar.
  Dos términos negativos dan una falsa cota positiva. LEM-023 usa correcciones por bloque.
- [FAIL-011](research/failed_attempts/FAIL-009-011.md). Un primo inerte de peso cero puede tener cuadrado de peso positivo.
  LEM-024 conserva el coste de sus múltiplos al cuadrado.
- [FAIL-012](research/failed_attempts/FAIL-012-013.md). Los multiplicadores pares hasta 16 ya impiden contraer para $s=13/12$.
- [FAIL-013](research/failed_attempts/FAIL-012-013.md). Una clase de llegada puede tener varios orígenes para el mismo multiplicador. LEM-028 cuenta todos.
