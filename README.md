<div align="center">

<h1>CarmichaelLab</h1>

<p>
  <strong>Entorno científico reproducible, computacional y de demostración formal en Lean 4</strong><br />
  Investigación matemática sobre la conjetura de Carmichael para la función totiente de Euler (1907 / 1922)
</p>

<p>
  <a href="BITACORA.md">Bitácora</a> &middot;
  <a href="ML/README.md">PomeranceML</a> &middot;
  <a href="divulgador/hyp005/tratado_hyp005.pdf">Tratado HYP-005 (PDF)</a> &middot;
  <a href="divulgador/monografia_carmichael.pdf">Monografía (PDF)</a> &middot;
  <a href="paper/main.tex">Manuscrito (LaTeX)</a> &middot;
  <a href="STATE.md">Estado vivo</a> &middot;
  <a href="lean/README.md">Lean 4</a> &middot;
  <a href="LITERATURE_INDEX.md">Literatura</a> &middot;
  <a href="TOOLS.md">Herramientas</a>
</p>

<p>
  <strong>Estado de la conjetura:</strong> Abierta &nbsp;|&nbsp;
  <strong>Verificación formal:</strong> 124 declaraciones auditadas en Lean 4.36.0 (0 <code>sorry</code>, 0 axiomas propios)
</p>

</div>

<h2>Enunciado del problema</h2>

<p>
  Sea $\varphi : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ la función totiente de Euler y defínase la multiplicidad de preimagen
  $A(k) = \lvert\varphi^{-1}(k)\rvert$. La <strong>conjetura de Carmichael</strong> afirma que para todo entero positivo $n$
  existe un entero positivo $m \neq n$ tal que $\varphi(m) = \varphi(n)$; de forma equivalente:
</p>

$$A(k) \neq 1 \qquad \text{para todo } k \in \mathbb{Z}_{>0}.$$

<p>
  Este repositorio separa explícitamente el problema de los números de Carmichael, la función $\lambda(n)$ y la conjetura de Sierpiński
  (resuelta para todo $k \ge 2$ por Ford, 1999). Todos los detalles formales y convenciones se recogen en
  <a href="PROBLEM.md">PROBLEM.md</a> y <a href="NOTATION.md">NOTATION.md</a>.
</p>

<h2>Navegación principal</h2>

<table>
  <thead>
    <tr>
      <th align="left">Sección</th>
      <th align="left">Ubicación</th>
      <th align="left">Propósito</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Bitácora y estadísticas</strong></td>
      <td><a href="BITACORA.md">BITACORA.md</a></td>
      <td>Registro cronológico de hitos, tiempos de razonamiento, modelos/suscripciones, estadísticas de teoremas, hipótesis y experimentos.</td>
    </tr>
    <tr>
      <td><strong>Tratado base HYP-005 (español)</strong></td>
      <td><a href="divulgador/hyp005/tratado_hyp005.tex">tratado_hyp005.tex</a> &middot; <a href="divulgador/hyp005/tratado_hyp005.pdf">PDF (42 págs.)</a></td>
      <td>Tratado formal y autocontenido centrado en <code>HYP-005</code>: definiciones desde cero, demostraciones completas, operador $T$, cadenas de conservación, lema de eliminación, <code>LEM-038</code>, variaciones, 7 tablas exactas y contraejemplos certificados.</td>
    </tr>
    <tr>
      <td><strong>PomeranceML (Machine Learning)</strong></td>
      <td><a href="ML/README.md">ML/README.md</a> &middot; <a href="ML/paper/main.pdf">Paper ML (PDF)</a></td>
      <td>Módulo experimental en Rust + Python (8.04M evaluaciones exactas limpias, 12 modelos ML, 13 notebooks ejecutados y descubrimientos sobre $W(n)$).</td>
    </tr>
    <tr>
      <td><strong>Monografía de estudio y divulgación</strong></td>
      <td><a href="divulgador/monografia_carmichael.tex">monografia_carmichael.tex</a> &middot; <a href="divulgador/monografia_carmichael.pdf">PDF (18 págs.)</a></td>
      <td>Paper formal expositivo en español (<code>amsart</code>) con historia, demostraciones paso a paso, tablas exactas, ejemplos pequeños y de gran escala y catálogo de los 95 teoremas en Lean 4.</td>
    </tr>
    <tr>
      <td><strong>Artículo científico (Paper)</strong></td>
      <td><a href="paper/main.tex">paper/main.tex</a> &middot; <a href="paper/main.pdf">paper/main.pdf</a></td>
      <td>Manuscrito <code>amsart</code> en inglés; albergará el artículo definitivo al consolidarse resultados rigurosos.</td>
    </tr>
    <tr>
      <td><strong>Estado vivo</strong></td>
      <td><a href="STATE.md">STATE.md</a></td>
      <td>Resumen compacto del estado actual, dependencias abiertas y siguiente objetivo matemático.</td>
    </tr>
    <tr>
      <td><strong>Protocolo de investigación</strong></td>
      <td><a href="AGENTS.md">AGENTS.md</a> &middot; <a href="ASTRA_START.md">ASTRA_START.md</a></td>
      <td>Directrices de rigor epistémico, filtro de Pomerance, poda adversarial y auditoría en Lean 4.</td>
    </tr>
    <tr>
      <td><strong>Formalización en Lean 4</strong></td>
      <td><a href="lean/README.md">lean/README.md</a> &middot; <a href="lean/CarmichaelLab/">lean/CarmichaelLab/</a></td>
      <td>Módulos compilados sobre Lean <code>4.36.0</code> y Mathlib <code>v4.36.0</code> con auditoría de axiomas.</td>
    </tr>
    <tr>
      <td><strong>Resultados y estrategias</strong></td>
      <td><a href="research/strategies/">strategies/</a> &middot; <a href="research/lemmas/">lemmas/</a> &middot; <a href="research/failed_attempts/">failed_attempts/</a></td>
      <td>Líneas de ataque (<code>STR</code>), lemas (<code>LEM</code>), refutaciones (<code>FAIL</code>) y auditorías (<a href="research/proofs/">proofs/</a>).</td>
    </tr>
    <tr>
      <td><strong>Experimentos computacionales</strong></td>
      <td><a href="python/experiments/">python/experiments/</a></td>
      <td>Scripts exactos y reproducibles (p. ej., <a href="python/experiments/exp001_hyp003_explorer.py">exp001_hyp003_explorer.py</a>).</td>
    </tr>
    <tr>
      <td><strong>Biblioteca y conocimiento</strong></td>
      <td><a href="LITERATURE_INDEX.md">LITERATURE_INDEX.md</a> &middot; <a href="KNOWLEDGE_INDEX.md">KNOWLEDGE_INDEX.md</a></td>
      <td>25 trabajos indexados (16 PDFs de acceso abierto descargados), BibTeX y base de conocimiento.</td>
    </tr>
    <tr>
      <td><strong>Infraestructura y entorno</strong></td>
      <td><a href="ENVIRONMENT_REPORT.md">ENVIRONMENT_REPORT.md</a> &middot; <a href="TOOLS.md">TOOLS.md</a></td>
      <td>Auditoría del sistema, versiones exactas y puentes CLI/JSON entre Python, Rust, PARI/GP y Lean 4.</td>
    </tr>
  </tbody>
</table>

<h2>Estructura lógica de la investigación</h2>

<p>
  La demostración de la conjetura exige descartar simultáneamente dos clases excluyentes de posibles contraejemplos:
</p>

<table>
  <thead>
    <tr>
      <th align="left">Frente</th>
      <th align="left">Caracterización</th>
      <th align="left">Verificado en Lean 4</th>
      <th align="left">Obligación abierta</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Rama 1: Barrera de Pomerance</strong></td>
      <td>Enteros $n$ tales que $(p - 1) \mid \varphi(n) \implies p^2 \mid n$ para todo primo $p$.</td>
      <td>
        Suficiencia y reducción a $a^2$ (<code>LEM-007</code>, <code>LEM-008</code>); primer primo ausente (<code>LEM-010</code>);
        menor no-divisor $Q = q^a$ con $q$ primo impar y $a \ge 2$ (<code>LEM-012</code>, <code>LEM-013</code>);
        cotas ponderadas en $\mathcal{C}_Q$ (<code>LEM-014</code>, <code>LEM-016</code>), cadenas de primos
        (<code>LEM-017</code>&ndash;<code>LEM-020</code>), criba finita y certificado corto (<code>LEM-025</code>, <code>LEM-027</code>),
        y transferencia de pesos/telescopado discreto (<code>LEM-028</code>, <code>LEM-029</code>).
      </td>
      <td>
        Eliminar la dependencia de $(\alpha, x_*)$ de FLP 2.4 en <code>STR-007</code> mediante una estimación individual por
        módulo primo, auditar de forma independiente la prosa analítica y cubrir el conjunto finito $q^a < R_*$.
      </td>
    </tr>
    <tr>
      <td><strong>Rama 2: Fuera de Pomerance</strong></td>
      <td>Enteros con al menos un primo exterior $p \nmid n$ tal que $(p - 1) \mid \varphi(n)$ o un primo simple $p \parallel n$.</td>
      <td>
        Criterios exactos de eliminación e inserción individual (<code>LEM-005</code>, <code>LEM-006</code>) e
        intercambio simultáneo de soportes (<code>LEM-009</code>), ilustrado en $1806^2$.
      </td>
      <td>
        Demostrar la existencia general de un soporte admisible $S \neq S_n$ que satisfaga las condiciones de <code>LEM-009</code>.
      </td>
    </tr>
  </tbody>
</table>

<h2>Arquitectura del repositorio</h2>

<table>
  <thead>
    <tr>
      <th align="left">Directorio</th>
      <th align="left">Contenido</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>environment/</code></td>
      <td>Auditoría de hardware y software (<a href="environment/SYSTEM.md">SYSTEM.md</a>), versiones exactas (<a href="environment/VERSIONS.md">VERSIONS.md</a>) y scripts de diagnóstico.</td>
    </tr>
    <tr>
      <td><code>literature/</code></td>
      <td>PDFs de acceso abierto verificados con SHA-256, textos extraídos, 18 fichas en <code>notes/</code>, <code>references.bib</code> e índice JSON.</td>
    </tr>
    <tr>
      <td><code>knowledge/</code></td>
      <td>Definiciones, teoremas conocidos, reformulaciones equivalentes, técnicas y problemas abiertos con identificadores persistentes.</td>
    </tr>
    <tr>
      <td><code>python/</code></td>
      <td>Entorno aislado <code>uv</code> (CPython 3.12), paquete <code>carmichaellab</code>, buscador local <code>clab-search</code>, experimentos y suite <code>pytest</code>/<code>hypothesis</code>.</td>
    </tr>
    <tr>
      <td><code>rust/</code></td>
      <td>Crate <code>carmichaellab-rs</code> y CLI JSON <code>carmichaellab-cli</code> para aritmética exacta, factorización simbólica y certificados de Pratt.</td>
    </tr>
    <tr>
      <td><code>lean/</code></td>
      <td>Proyecto Lean 4 y Mathlib con la declaración exacta <code>CarmichaelConjecture</code>, módulos auxiliares y <code>audit_axioms.lean</code>.</td>
    </tr>
    <tr>
      <td><code>pari/</code> &middot; <code>sage/</code></td>
      <td>Ejemplos ejecutables de PARI/GP 2.19.1 y documentación de integración con SageMath.</td>
    </tr>
    <tr>
      <td><code>research/</code></td>
      <td>Estrategias, hipótesis, lemas, auditorías de pruebas formales, intentos refutados y descubrimientos.</td>
    </tr>
    <tr>
      <td><code>paper/</code></td>
      <td>Plantilla LaTeX (<code>amsart</code>), bibliografía integrada y PDF compilado.</td>
    </tr>
    <tr>
      <td><code>scripts/</code></td>
      <td>Automatización en PowerShell (<a href="scripts/lab.ps1">lab.ps1</a>), descarga e indexación bibliográfica.</td>
    </tr>
  </tbody>
</table>

<details>
  <summary><strong>Comandos de verificación rápida</strong></summary>

```powershell
.\scripts\lab.ps1 doctor        # Verifica herramientas instaladas
.\scripts\lab.ps1 test-python   # Pruebas unitarias, Hypothesis y puentes
.\scripts\lab.ps1 test-rust     # Pruebas y compilación release de Rust
.\scripts\lab.ps1 build-lean    # Compila Lean 4 y verifica ausencia de sorry/admit
.\scripts\lab.ps1 test-pari     # Ejecuta ejemplos de PARI/GP
.\scripts\lab.ps1 build-paper   # Compila paper/main.tex -> paper/main.pdf
.\scripts\lab.ps1 verify-all    # Verificación completa del laboratorio
```

<p>En entornos POSIX / Git Bash está disponible <a href="Makefile">Makefile</a> con los mismos objetivos.</p>

</details>
