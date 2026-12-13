"""Subprocess/JSON bridges connecting Python <-> Rust, Lean 4, PARI/GP, and SageMath."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .corpus import find_repo_root


def _exe_name(base: str) -> str:
    return f"{base}.exe" if os.name == "nt" else base


def call_rust_cli(command: str, payload: dict[str, Any], timeout: float = 30.0) -> dict[str, Any]:
    """Invoke the compiled CarmichaelLab Rust CLI with JSON stdin/stdout."""
    root = find_repo_root()
    candidates = [
        root / "rust" / "target" / "release" / _exe_name("carmichaellab-cli"),
        root / "rust" / "target" / "debug" / _exe_name("carmichaellab-cli"),
    ]
    exe = next((p for p in candidates if p.exists()), None)
    if exe is None:
        raise FileNotFoundError("Rust CLI binary not built. Run cargo build --release in rust/.")
    proc = subprocess.run(
        [str(exe), command],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        timeout=timeout,
        check=True,
    )
    return json.loads(proc.stdout)


def check_lean_file(rel_path: str, timeout: float = 120.0) -> dict[str, Any]:
    """Compile/check a single Lean 4 file via `lake env lean`."""
    root = find_repo_root()
    lean_dir = root / "lean"
    elan_bin = Path.home() / ".elan" / "bin"
    env = os.environ.copy()
    if elan_bin.exists():
        env["PATH"] = f"{elan_bin}{os.pathsep}{env.get('PATH', '')}"
    proc = subprocess.run(
        ["lake", "env", "lean", rel_path],
        cwd=str(lean_dir),
        env=env,
        text=True,
        capture_output=True,
        timeout=timeout,
    )
    return {
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "ok": proc.returncode == 0,
    }


def call_pari_gp(expression: str, timeout: float = 30.0) -> str:
    """Evaluate a PARI/GP expression via `gp -q -f` if PARI/GP is installed."""
    root = find_repo_root()
    gp_candidates = [
        shutil.which("gp"),
        str(root / "environment" / "tools" / "pari" / "gp64.exe"),
        str(root / "environment" / "tools" / "pari" / "gp.exe"),
    ]
    gp_bin = next((p for p in gp_candidates if p and Path(p).exists()), None)
    if gp_bin is None:
        raise FileNotFoundError("PARI/GP (gp) is not installed.")
    proc = subprocess.run(
        [gp_bin, "-q", "-f"],
        input=f"{expression}\nquit\n",
        text=True,
        capture_output=True,
        timeout=timeout,
        check=True,
    )
    return proc.stdout.strip()


def call_sage(code: str, timeout: float = 60.0) -> str:
    """Evaluate a SageMath snippet if `sage` is installed."""
    sage_bin = shutil.which("sage")
    if sage_bin is None:
        raise FileNotFoundError("SageMath (sage) is not installed on this host.")
    proc = subprocess.run(
        [sage_bin, "-c", code],
        text=True,
        capture_output=True,
        timeout=timeout,
        check=True,
    )
    return proc.stdout.strip()
