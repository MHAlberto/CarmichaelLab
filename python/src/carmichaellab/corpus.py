"""Local search engine over literature index, notes, extracted texts, and knowledge base."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def find_repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in [here] + list(here.parents):
        if (parent / "literature" / "index.json").exists():
            return parent
    raise FileNotFoundError("Could not locate CarmichaelLab root containing literature/index.json")


def load_index(root: Path | None = None) -> dict:
    root = root or find_repo_root()
    return json.loads((root / "literature" / "index.json").read_text(encoding="utf-8"))


def search_corpus(
    query: str,
    scope: str = "all",
    max_hits: int = 10,
    context_chars: int = 180,
    root: Path | None = None,
) -> list[dict]:
    """Search literature notes, knowledge base, and/or extracted PDF texts locally."""
    root = root or find_repo_root()
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    files: list[tuple[str, Path]] = []

    if scope in ("all", "knowledge"):
        for p in sorted((root / "knowledge").rglob("*.md")):
            files.append(("knowledge", p))
    if scope in ("all", "notes"):
        for p in sorted((root / "literature" / "notes").glob("*.md")):
            files.append(("note", p))
    if scope in ("all", "text"):
        for p in sorted((root / "literature" / "text").glob("*.txt")):
            files.append(("text", p))

    hits: list[dict] = []
    for kind, path in files:
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for match in pattern.finditer(content):
            start = max(0, match.start() - context_chars)
            end = min(len(content), match.end() + context_chars)
            snippet = " ".join(content[start:end].split())
            line_no = content.count("\n", 0, match.start()) + 1
            hits.append(
                {
                    "kind": kind,
                    "file": str(path.relative_to(root)).replace("\\", "/"),
                    "line": line_no,
                    "snippet": snippet,
                }
            )
            if len(hits) >= max_hits:
                return hits
    return hits


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Search CarmichaelLab corpus locally")
    parser.add_argument("query", nargs="?", help="Search string")
    parser.add_argument("--scope", choices=["all", "knowledge", "notes", "text"], default="all")
    parser.add_argument("--max-hits", type=int, default=10)
    parser.add_argument("--list-papers", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = find_repo_root()
    if args.list_papers:
        idx = load_index(root)
        if args.json:
            print(json.dumps(idx["papers"], indent=2))
        else:
            for p in idx["papers"]:
                tag = "PDF" if p.get("sha256") else "REF"
                print(f"[{tag}] {p['id']:28s} ({p['year']}) - {p['title']}")
        return

    if not args.query:
        parser.error("Provide a search query or --list-papers")

    hits = search_corpus(args.query, scope=args.scope, max_hits=args.max_hits, root=root)
    if args.json:
        print(json.dumps(hits, indent=2))
    else:
        for h in hits:
            print(f"[{h['kind']}] {h['file']}:{h['line']} :: {h['snippet']}")


if __name__ == "__main__":
    main()
