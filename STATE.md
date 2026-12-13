# STATE.md · 13 de diciembre de 2026 · Sesión 3

**Conjetura abierta.** Sin demostración candidata. HYP-001 a HYP-004 siguen abiertas en el laboratorio.

- Sesiones 1 y 2. [STR-001 a 003](research/strategies/STR-001-003.md) y
  [STR-004](research/strategies/STR-004.md). Bajo Pomerance el primer no divisor
  de $M=\varphi(n)$ es $Q=q^a$ con $q$ primo impar y $a\ge2$.
  [LEM-009](research/lemmas/LEM-009.md) da el criterio exacto de intercambio.
- Sesión 3. [LEM-017 a 019](research/lemmas/LEM-017-019.md) y
  [LEM-020](research/lemmas/LEM-020.md). Si $P(n)$, el número $N_q(X)$ de primos
  $1+qk$, $1\le k\le X$, es a lo sumo
  $B_Q(X)+\lfloor X/q^{a-1}\rfloor+a-2$, con $B_Q$ el recuento de obstrucciones
  por cadenas. HYP-004 pide superar ese umbral en algún $X$ para cada par.
  Para unicidad general se conserva la cota de no divisores de $n/\operatorname{rad}(n)$.
- [STR-005](research/strategies/STR-005.md). En prosa, aplicando los lemas
  2.4 y 3.1 de Ford–Luca–Pomerance, a lo sumo una base prima podría fallar
  en cada intervalo $Y\le Q\le Y^C$ con $C\ge1$ fijo e $Y$ suficientemente grande.
  No hay eliminación global de la excepción. [Descartes](research/failed_attempts/FAIL-007-008.md).
- [Auditoría](research/proofs/auditoria-sesion-3.md). 18 teoremas nuevos,
  64 auditados. Lean cubre la parte finita. Falta revisión independiente del análisis.

**Siguiente paso.** Para el posible conductor excepcional buscar una estimación
inferior de $N_q(Q^B)$ del orden de al menos $Q^{B-1/3}$ con $B\ge1$ fijo,
sin aplicar el lema 2.4 al conductor que excluye. Las escalas pequeñas y los contraejemplos fuera de Pomerance requieren
argumentos separados. No extrapolar la cota analítica a exponentes $B$ variables.
