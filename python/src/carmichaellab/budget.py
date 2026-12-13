"""Computational budget management: time/memory guards, core limits, checkpoints, and caching."""
from __future__ import annotations

from dataclasses import dataclass, asdict
import hashlib
import json
import os
import random
import time
import tracemalloc
from pathlib import Path
from typing import Any, Callable


@dataclass
class BudgetConfig:
    max_seconds: float = 30.0
    max_memory_mb: float = 1024.0
    max_workers: int = min(4, os.cpu_count() or 1)
    seed: int = 20261213


class CheckpointStore:
    """JSON checkpoint & cache store for resumable experiments."""

    def __init__(self, directory: Path) -> None:
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        safe = hashlib.sha256(key.encode("utf-8")).hexdigest()[:24]
        return self.directory / f"{safe}.json"

    def save(self, key: str, payload: dict[str, Any]) -> Path:
        path = self._path(key)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"key": key, "payload": payload}, indent=2), encoding="utf-8")
        tmp.replace(path)
        return path

    def load(self, key: str) -> dict[str, Any] | None:
        path = self._path(key)
        if not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8"))["payload"]


class ExperimentRunner:
    """Runs bounded, reproducible experiments with timing, peak memory, and cancellation checks."""

    def __init__(self, config: BudgetConfig | None = None, log_file: Path | None = None) -> None:
        self.config = config or BudgetConfig()
        self.log_file = log_file

    def run(self, name: str, fn: Callable[[Callable[[], bool]], Any]) -> dict[str, Any]:
        random.seed(self.config.seed)
        start = time.perf_counter()
        tracemalloc.start()
        timed_out = False

        def should_stop() -> bool:
            nonlocal timed_out
            if (time.perf_counter() - start) >= self.config.max_seconds:
                timed_out = True
                return True
            _, peak = tracemalloc.get_traced_memory()
            if (peak / (1024 * 1024)) >= self.config.max_memory_mb:
                timed_out = True
                return True
            return False

        try:
            result = fn(should_stop)
        finally:
            _, peak_bytes = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            elapsed = time.perf_counter() - start

        record = {
            "experiment": name,
            "elapsed_seconds": round(elapsed, 6),
            "peak_memory_mb": round(peak_bytes / (1024 * 1024), 4),
            "budget_exceeded": timed_out,
            "config": asdict(self.config),
            "result": result,
        }
        if self.log_file is not None:
            self.log_file.parent.mkdir(parents=True, exist_ok=True)
            with self.log_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(record) + "\n")
        return record
