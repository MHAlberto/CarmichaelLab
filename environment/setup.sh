#!/usr/bin/env bash
# Reproducible user-space environment setup script for CarmichaelLab (Linux/macOS/Git Bash)
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$HOME/.elan/bin:$PATH"

echo "=== 1. Sync Python environment (uv) ==="
(cd python && uv sync --python 3.12 --extra dev)

echo "=== 2. Build Rust workspace ==="
(cd rust && cargo build --release && cargo test)

echo "=== 3. Fetch Mathlib cache & build Lean 4 project ==="
(cd lean && lake exe cache get && lake build)

echo "=== Setup complete ==="
