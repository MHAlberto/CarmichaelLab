# STATE.md · 13 de diciembre de 2026 · Sesión 5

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
- [Sesión 5 · STR-007](research/strategies/STR-007.md). Para $X=Q^B$,
  [LEM-028 y 029](research/lemmas/LEM-028-029.md) dan en prosa
  $U\le C(B)XQ^{-5/12}$ con constante explícita. Se cuantificaron las
  ramas regular y excepcional por separado. El umbral global $R_*$
  todavía depende de $\alpha,x_*$ de FLP 2.4.
- [Auditoría](research/proofs/auditoria-sesion-5.md). 95 teoremas auditados,
  15 nuevos. Lean verifica la transferencia desde una cota de columnas,
  los pesos, la cola coprima y la comparación condicional. Faltan el recuento
  modular de cada columna y el paso de las potencias de primo a (10).
  [FAIL-012 y 013](research/failed_attempts/FAIL-012-013.md).

**Siguiente paso.** Obtener constantes para un módulo primo individual.
Buscar $B_0,R$ explícitos tales que si $Q\ge R$ y
$N_q(Q^{B_0})<Q^{B_0-1/3}$, exista un cero real con
$(1-\beta)\log Q\le1/(1000\cdot30001)$. Esto permitiría usar la rama
excepcional de STR-007 sin el par desconocido de FLP. Por debajo del
umbral, [LEM-027](research/lemmas/LEM-027.md) ofrece un criterio suficiente
de $a-1$ primos con $0<k<q^{a-1}$. No se sabe si cubre todos los pares.
