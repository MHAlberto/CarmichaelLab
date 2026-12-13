"""Tests for local corpus search and computational budget controller."""
from __future__ import annotations

from pathlib import Path
from carmichaellab.budget import BudgetConfig, CheckpointStore, ExperimentRunner
from carmichaellab.corpus import load_index, search_corpus


def test_literature_index_and_search() -> None:
    idx = load_index()
    assert idx["count"] >= 15
    assert idx["downloaded_pdfs"] >= 10
    hits = search_corpus("Pomerance", scope="knowledge", max_hits=5)
    assert len(hits) >= 1
    assert any("pomerance" in h["snippet"].lower() for h in hits)


def test_budget_and_checkpoint(tmp_path: Path) -> None:
    store = CheckpointStore(tmp_path / "ckpt")
    store.save("exp1", {"step": 3, "ok": True})
    assert store.load("exp1") == {"step": 3, "ok": True}

    runner = ExperimentRunner(BudgetConfig(max_seconds=5.0, seed=42), log_file=tmp_path / "log.jsonl")
    rec = runner.run("smoke", lambda stop: {"stopped": stop(), "value": 123})
    assert rec["budget_exceeded"] is False
    assert rec["result"]["value"] == 123
    assert (tmp_path / "log.jsonl").exists()
