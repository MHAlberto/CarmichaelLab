# STATE.md · 13 de diciembre de 2026 · Sesión 2

**Conjetura abierta.** Sin demostración candidata. Ningún entero de Pomerance
ha sido construido ni se ha demostrado su inexistencia.

- Sesión 1. [STR-001 a 003](research/strategies/STR-001-003.md) y
  [auditoría](research/proofs/auditoria-2026-12-13.md). LEM-005 a 010 cubren
  descenso, inserción, intercambio exacto, suficiencia de Pomerance y primer
  primo ausente. El cierre débil admite $1806$.
- Sesión 2. [STR-004](research/strategies/STR-004.md). El caso $2q^2+1$ se
  cierra módulo 3, solo sirve $q=3$. HYP-001 sigue sin demostración.
- [LEM-011 a 014](research/lemmas/LEM-011-014.md). Bajo Pomerance, el menor
  positivo que no divide a $\varphi(n)$ es $q^a$ con $q$ primo impar y
  $a\ge2$. Hay a lo sumo $a-2$ primos $1+qk$ con $0<k<q^a$ y $q\nmid k$.
  Para un contraejemplo general, la primera falta de $n/\operatorname{rad}(n)$
  es también potencia prima, sin excluir la base 2.
- [LEM-015 y descartes](research/failed_attempts/FAIL-005-006.md). No bastan
  multiplicadores fijos. [LEM-016](research/lemmas/LEM-016.md) admite cofactores
  mayores y suma las valuaciones. HYP-002 implica HYP-003 y esta excluiría
  Pomerance. Ambas están pendientes.
- [Auditoría de la sesión 2](research/proofs/auditoria-sesion-2.md). Se verificaron
  16 teoremas nuevos en Lean. Ninguna hipótesis de suministro de primos figura como axioma.

**Siguiente paso.** Para $q$ primo impar, $L=\operatorname{mcm}(1,\ldots,q^2-1)$,
estudiar la existencia de $d\mid L/q$ con $1+qd$ primo. Empezar con
$d=uv$, $u,v<q^2$ coprimos entre sí y con $q$. Esto solo aborda $a=2$.
Quedarían los exponentes superiores y el problema de construir otro soporte
fuera de Pomerance mediante LEM-009.
