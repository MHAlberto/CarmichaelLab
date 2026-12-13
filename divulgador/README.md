# Carpeta de Estudio y Divulgación — CarmichaelLab

Esta carpeta contiene la **monografía expositiva formal** en español ([monografia_carmichael.tex](monografia_carmichael.tex) y [monografia_carmichael.pdf](monografia_carmichael.pdf)) diseñada para estudiar a fondo toda la teoría matemática detrás de la conjetura de Carmichael, la literatura clásica y los resultados obtenidos y formalizados en Lean 4 durante el proyecto.

## Contenido

- `monografia_carmichael.tex` / `monografia_carmichael.pdf` — Monografía formal (`amsart`) con demostraciones paso a paso, tablas exactas y ejemplos numéricos (pequeños, de 33 dígitos y simbólicos de $>72\,000$ dígitos), sin gráficos.
- `secciones/` — Las 8 secciones modulares de la monografía.
- `references.bib` — Bibliografía BibTeX integrada (18 artículos del corpus).
- `scripts/generar_ejemplos.py` — Script reproducible en Python que verifica cada cálculo y tabla incluida en el documento.

## Recompilación del PDF

```powershell
Set-Location divulgador
pdflatex -interaction=nonstopmode monografia_carmichael.tex
bibtex monografia_carmichael
pdflatex -interaction=nonstopmode monografia_carmichael.tex
pdflatex -interaction=nonstopmode monografia_carmichael.tex
```
