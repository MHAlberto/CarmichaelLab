# STATE.md · 13 de diciembre de 2026 · Sesión 4

**Conjetura abierta.** No hay una demostración completa. HYP-004 universal
y la inexistencia de enteros de Pomerance siguen pendientes.

- [Sesiones 1–2](research/strategies/STR-004.md). Si $P(n)$, el primer
  entero positivo que no divide a $\varphi(n)$ es $Q=q^a$, con $q$ primo
  impar y $a\ge2$. Fuera de Pomerance sigue pendiente construir otro
  soporte con [LEM-009](research/lemmas/LEM-009.md).
- [Sesión 3](research/strategies/STR-005.md). Lean prueba que bajo $P(n)$,
  $N_q(X)\le U=B_Q(X)+\lfloor X/q^{a-1}\rfloor+a-2$ en toda escala.
  HYP-004 pide superar $U$ para algún $X$ en cada par.
- [Sesión 4 · STR-006](research/strategies/STR-006.md). Argumento en prosa
  para $Q$ suficientemente grande, incluido el posible conductor excepcional.
  [LEM-021 y 022](research/lemmas/LEM-021-022.md) controlan la masa armónica.
  [LEM-023 y 024](research/lemmas/LEM-023-024.md) proponen una criba que da
  $N_q(Q^{30000})\gg Q^{30000-1/3}$ en la rama excepcional especificada.
  Pendiente de revisión independiente y formalización analítica.
- [Auditoría](research/proofs/auditoria-sesion-4.md). 16 teoremas nuevos,
  80 auditados en total. Lean cubre los pasos finitos y la implicación
  condicional desde los dos rangos. [FAIL-009 a 011](research/failed_attempts/FAIL-009-011.md).

**Siguiente paso.** Revisar las estimaciones uniformes de STR-006 y obtener
una versión efectiva del umbral $Q_0$ empezando por la cota de cadenas
de STR-005. [LEM-027](research/lemmas/LEM-027.md) prueba que para cada par
restante bastan $a-1$ primos $1+qk$ con $0<k<q^{a-1}$. Esa condición corta
es suficiente. Si falla, aún se pueden ensayar otras escalas.
