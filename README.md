# CarmichaelLab

**CarmichaelLab** es un entorno científico reproducible, computacional y de demostración formal en **Lean 4** dedicado a investigar la **conjetura de Carmichael sobre la función totiente de Euler** (1907 / 1922):

> Para todo entero positivo $n$, existe un entero positivo $m \neq n$ tal que $\varphi(m) = \varphi(n)$.  
> Equivalentemente, $A(k) = \#\varphi^{-1}(k) \neq 1$ para todo $k \in \mathbb{Z}_{>0}$.

**Estado actual:** **CONJETURA ABIERTA** · **46 teoremas verificados en Lean 4** (0 `sorry`, 0 `admit`, 0 axiomas propios).

---

## Accesos directos principales

| Sección | Archivo / Ruta | Descripción |
|---|---|---|
| 📖 **Bitácora del proyecto** | [BITACORA.md](BITACORA.md) | Registro cronológico completo de hitos, sesiones de Astra, hipótesis y experimentos |
| 📄 **Artículo científico (Paper)** | [paper/main.tex](paper/main.tex) · [paper/main.pdf](paper/main.pdf) | Plantilla `amsart` en inglés (aquí se consolidará el paper final cuando existan resultados definitivos) |
| 🧠 **Estado vivo** | [STATE.md](STATE.md) | Resumen compacto del estado actual y próximo objetivo matemático |
| 🎯 **Problema y notación** | [PROBLEM.md](PROBLEM.md) · [NOTATION.md](NOTATION.md) | Enunciado exacto, desambiguaciones e identificadores persistentes (`DEF`, `THM`, `LEM`, `HYP`, `FAIL`) |
| 🤖 **Protocolo de Astra** | [AGENTS.md](AGENTS.md) · [ASTRA_START.md](ASTRA_START.md) | Reglas de investigación, poda adversarial y auditoría formal |
| ✅ **Formalización en Lean 4** | [lean/README.md](lean/README.md) · [lean/CarmichaelLab/](lean/CarmichaelLab/) | Lean `4.36.0` + Mathlib `v4.36.0`, 46 teoremas auditados con `#print axioms` |
| 🔬 **Investigación activa** | [research/strategies/](research/strategies/) · [research/lemmas/](research/lemmas/) · [research/failed_attempts/](research/failed_attempts/) | Estrategias (`STR`), lemas (`LEM`), refutaciones (`FAIL`) y auditorías (`research/proofs/`) |
| 📊 **Experimentos** | [python/experiments/](python/experiments/) | Scripts exactos y reproducibles (e.g., [exp001_hyp003_explorer.py](python/experiments/exp001_hyp003_explorer.py)) |
| 📚 **Literatura y conocimiento** | [LITERATURE_INDEX.md](LITERATURE_INDEX.md) · [KNOWLEDGE_INDEX.md](KNOWLEDGE_INDEX.md) | 18 artículos indexados (11 PDFs OA descargados), BibTeX y base de conocimiento |
| 🛠️ **Entorno y herramientas** | [TOOLS.md](TOOLS.md) · [ENVIRONMENT_REPORT.md](ENVIRONMENT_REPORT.md) | Python (`uv`), Rust, PARI/GP 2.19.1, Lean 4 y puentes CLI/JSON |

---

## Mapa lógico actual de la investigación

```text
                Conjetura de Carmichael
            (No existe ningún solitario n)
                          │
        ┌─────────────────┴─────────────────┐
        ▼                                   ▼
   RAMA 1: Pomerance                RAMA 2: Fuera de Pomerance
   (Ningún primo exterior           (Sí hay primos exteriores
    con p-1 | φ(n))                  p ∤ n con p-1 | φ(n))
        │                                   │
   [LEM-007, LEM-008] ✅              [LEM-005, LEM-006] ✅
   Reducido a cuadrados a²            (Quitar / añadir 1 primo)
        │                                   │
   [LEM-010, LEM-012, LEM-013] ✅     [LEM-009] ✅
   Primer no-divisor Q = q^a          (Intercambio mixto de
   con q primo impar, a ≥ 2            varios primos a la vez)
        │                                   │
   [LEM-014, LEM-016] ✅              [PENDIENTE] ❓
   HYP-002 ⇒ HYP-003 ⇒ ¬∃P(n)         Construcción / obstrucción
   (Abiertas; probadas en EXP-001)    de soportes fuera de P(n)
```

---

## Arquitectura del repositorio

- `environment/` — Auditoría del sistema ([SYSTEM.md](environment/SYSTEM.md)), versiones exactas ([VERSIONS.md](environment/VERSIONS.md)), `setup.sh` y `doctor.sh`.
- `literature/` — PDFs de acceso abierto, textos extraídos, 18 fichas en `notes/`, `references.bib`, `index.json` y `SEARCH_LOG.md`.
- `knowledge/` — Definiciones, teoremas conocidos, equivalencias, técnicas y problemas abiertos.
- `python/` — Entorno aislado `uv` (Python 3.12), biblioteca `carmichaellab`, buscador `clab-search`, experimentos y pruebas (`pytest` + `hypothesis`).
- `rust/` — Crate `carmichaellab-rs` y CLI JSON `carmichaellab-cli` para aritmética exacta de alto rendimiento y certificados de primalidad.
- `lean/` — Proyecto Lean 4 + Mathlib (`CarmichaelLab`) con todos los teoremas formalizados y `audit_axioms.lean`.
- `pari/` y `sage/` — Ejemplos ejecutables de PARI/GP 2.19.1 y documentación de SageMath.
- `research/` — Estrategias, hipótesis, lemas, auditorías de pruebas, intentos refutados y descubrimientos.
- `paper/` — Manuscrito LaTeX (`amsart`) listo para compilar con `pdflatex` + `bibtex` donde se integrará el artículo final.
- `scripts/` — Automatización ([lab.ps1](scripts/lab.ps1)), descarga e indexación bibliográfica.

---

## Verificación rápida del laboratorio

En Windows PowerShell:

```powershell
.\scripts\lab.ps1 doctor        # Verifica herramientas instaladas
.\scripts\lab.ps1 test-python   # Pruebas unitarias, Hypothesis y puentes
.\scripts\lab.ps1 test-rust     # Pruebas y compilación release de Rust
.\scripts\lab.ps1 build-lean    # Compila Lean 4 y verifica cero sorry/admit
.\scripts\lab.ps1 test-pari     # Ejecuta ejemplos de PARI/GP
.\scripts\lab.ps1 build-paper   # Compila paper/main.tex -> paper/main.pdf
.\scripts\lab.ps1 verify-all    # Verificación completa del laboratorio
```

En entornos POSIX / Git Bash también está disponible [Makefile](Makefile) con los mismos objetivos.
