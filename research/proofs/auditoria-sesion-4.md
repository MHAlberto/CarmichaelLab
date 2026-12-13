# Sesión 4 · Auditoría de la rama excepcional

**Dictamen.** El argumento de dos escalas para $Q$ suficientemente grande
es una prueba candidata en prosa, con las entradas FLP especificadas en
[STR-006](../strategies/STR-006.md). Los pasos finitos precisados aquí están
formalizados. No hay certificado Lean de la afirmación asintótica completa,
de HYP-004 universal ni de Carmichael. Autorrevisión de Astra, pendiente de
revisión independiente. No se afirma prioridad bibliográfica.

## Mapa de obligaciones

| Paso | Control adversarial | Evidencia |
|---|---|---|
| LEM-021 | Signo de la contribución constante en la suma parcial, error uniforme para $\beta\ge3/4$, caracteres par e impar, caso $q=3$ | Prosa |
| LEM-022 | Colisiones de $pm$ excluidas por $m\le z<p$, denominador $H(z)\ge1$ | Inyección y desigualdad finita en Lean. Aproximación de $H$ en prosa |
| LEM-023 | Signos de truncaciones, densidades $g(2)\le3/4$, signo de la clase tras extraer $d h$, uniformidad en $y$ | Desigualdad de productos en Lean. Distribución, evaluación de polinomios y errores en prosa |
| LEM-024 | Separar cuadrados inertes. La unidad se descuenta. La estimación local se suma aun si se repiten compuestos | Paso de masas a recuento en Lean bajo hipótesis explícitas. Estimaciones analíticas en prosa |
| LEM-025 | Un primo contado determina un único $k$ positivo y $k\le X$. El umbral requiere desigualdad estricta | Lean |
| LEM-026 | Orden $B_1,\theta,\lambda,\alpha,B_0$ y separación de las dos escalas | Prosa. Lean formaliza la implicación desde los dos rangos como premisas |
| LEM-027 | $X_*=q^{a-1}-1$ evita el primer múltiplo. No se afirma necesidad para otras escalas | Lean |

## Reproducción y fuentes

Desde la carpeta de Lean, `lake build` completó 6170 tareas.
`lake env lean audit_axioms.lean` revisó 80 declaraciones, 16 nuevas.
Los resultados dependen solo de subconjuntos de `propext`, `Classical.choice` y `Quot.sound`.
No se detectaron pruebas omitidas, axiomas locales ni decisión nativa en los
fuentes del proyecto. Los prefijos SHA-256 identifican los archivos revisados
antes de conversiones de fin de línea.

| Archivo | SHA-256 |
|---|---|
| SieveBlocks.lean | AB2A2F9F8949 |
| SiftedMass.lean | 8EFD02180BF9 |
| ExceptionalTransfer.lean | 5F1003CC52AD |
| ShortScale.lean | 7500A68212B9 |
| LEM-021-022.md | 9F8B8CD902C1 |
| LEM-023-024.md | C75EF787F7C5 |
| STR-006.md | D8D663DC5640 |

La lectura bibliográfica se hizo solo por el buscador local. Los fragmentos
usados y las hipótesis de FLP están identificados en STR-005 y STR-006.
La estimación de cadenas de STR-005 continúa siendo una dependencia analítica.
No se usaron experimentos como premisas.

## Qué debe comprobar una segunda revisión

1. Reconstruir (1) de LEM-021 desde la integral de la suma de la convolución
   y verificar que la constante de error no crece como $1/(1-\beta)$.
2. Rehacer la estimación de (4) en LEM-023 para todos los $d$ libres de
   cuadrados. Comprobar la suma de errores hasta $z^{262}$, especialmente
   para $y=\sqrt x$, y la cota de masa con multiplicidades en LEM-024.
3. Revisar que FLP 2.4 solo se use fuera del conductor excluido y que las
   constantes de (7) se fijen antes de tomar $Q$ grande.
4. Para hacer efectiva la reducción, identificar constantes en los lemas
   externos o sustituirlos por desigualdades explícitas. No se dispone de
   un valor de corte $Q_0$. La rama general de LEM-009 permanece abierta.
