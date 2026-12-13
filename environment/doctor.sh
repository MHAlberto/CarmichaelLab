#!/usr/bin/env bash
# Environment health check for CarmichaelLab
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$HOME/.elan/bin:$PATH"

echo "=== CarmichaelLab Doctor ==="
for cmd in git uv python3 rustc cargo elan lean lake pdflatex bibtex typst pdftotext; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "[OK] $cmd -> $(command -v "$cmd")"
  else
    echo "[MISSING] $cmd"
  fi
done
if [ -x "environment/tools/pari/gp64.exe" ] || command -v gp >/dev/null 2>&1; then
  echo "[OK] PARI/GP available"
else
  echo "[MISSING] PARI/GP"
fi
