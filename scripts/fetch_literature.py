"""Fetch open-access literature metadata and PDFs for CarmichaelLab."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab")
PDF_DIR = ROOT / "literature" / "pdf"
TEXT_DIR = ROOT / "literature" / "text"
PDF_DIR.mkdir(parents=True, exist_ok=True)
TEXT_DIR.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "CarmichaelLab-Research/1.0 (mailto:research@carmichaellab.local)"}


def oa_search(query: str, n: int = 10) -> list[dict]:
    url = (
        "https://api.openalex.org/works?search="
        + urllib.parse.quote(query)
        + f"&per-page={n}&select=id,doi,title,publication_year,authorships,primary_location,open_access,cited_by_count"
    )
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8")).get("results", [])


def arxiv_search(query: str, max_results: int = 10) -> list[dict]:
    url = (
        "https://export.arxiv.org/api/query?search_query="
        + urllib.parse.quote(query)
        + f"&start=0&max_results={max_results}"
    )
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as resp:
        xml_data = resp.read()
    root = ET.fromstring(xml_data)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for entry in root.findall("a:entry", ns):
        aid = entry.findtext("a:id", "", ns).strip()
        title = " ".join(entry.findtext("a:title", "", ns).split())
        published = entry.findtext("a:published", "", ns)[:4]
        authors = [a.findtext("a:name", "", ns) for a in entry.findall("a:author", ns)]
        out.append({"id": aid, "year": published, "title": title, "authors": authors})
    return out


def download_pdf(filename: str, url: str) -> tuple[str, int, str]:
    dest = PDF_DIR / filename
    if dest.exists() and dest.stat().st_size > 1000:
        data = dest.read_bytes()
        return ("EXISTS", len(data), hashlib.sha256(data).hexdigest())
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        if data[:4] == b"%PDF":
            dest.write_bytes(data)
            return ("OK", len(data), hashlib.sha256(data).hexdigest())
        return ("NOT_PDF", len(data), "")
    except Exception as exc:
        return (f"ERR: {exc}", 0, "")


def extract_all_texts() -> None:
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        txt = TEXT_DIR / (pdf.stem + ".txt")
        if txt.exists() and txt.stat().st_size > 100:
            continue
        subprocess.run(
            ["pdftotext", "-layout", str(pdf), str(txt)],
            check=False,
            capture_output=True,
        )


def main() -> None:
    print("=== OPENALEX SEARCH ===")
    for q in [
        "Carmichael totient conjecture",
        "On a conjecture of Carmichael Klee",
        "On Carmichael's conjecture Pomerance",
        "Some remarks on Euler phi function Erdos 1958",
    ]:
        print(f"\n-- Query: {q}")
        try:
            for w in oa_search(q, 6):
                authors = ", ".join(
                    a["author"]["display_name"] for a in w.get("authorships", [])[:3]
                )
                oa_url = (w.get("open_access") or {}).get("oa_url") or ""
                pdf_url = (w.get("primary_location") or {}).get("pdf_url") or ""
                print(
                    f"  {w.get('publication_year')} | cites={w.get('cited_by_count')} | "
                    f"{authors} | {w.get('title')} | doi={w.get('doi')} | pdf={pdf_url or oa_url}"
                )
        except Exception as exc:
            print(f"  ERR: {exc}")

    print("\n=== ARXIV SEARCH ===")
    try:
        for item in arxiv_search('all:"Carmichael" AND all:"totient" AND all:"conjecture"', 10):
            print(f"  {item['year']} | {', '.join(item['authors'][:3])} | {item['title']} | {item['id']}")
    except Exception as exc:
        print(f"  ERR: {exc}")

    print("\n=== EXTRA OPEN-ACCESS DOWNLOADS ===")
    extras = [
        ("1958_erdos_some_remarks_on_eulers_phi_function.pdf", "https://eudml.org/doc/206104/download"),
        ("1958_erdos_some_remarks_on_eulers_phi_function.pdf", "https://www.impan.pl/shop/en/publication/transaction/download/product/93017"),
        ("2007_smarandache_on_carmichaels_conjecture.pdf", "https://arxiv.org/pdf/0704.2453.pdf"),
    ]
    for fname, url in extras:
        status, size, sha = download_pdf(fname, url)
        print(f"  {status:12s} | {size:8d} | {sha[:16]:16s} | {fname} ({url})")

    extract_all_texts()
    print("\n=== DOWNLOADED PDFS & EXTRACTED TEXTS ===")
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
        txt = TEXT_DIR / (pdf.stem + ".txt")
        tsize = txt.stat().st_size if txt.exists() else 0
        print(f"  {pdf.name} | pdf={pdf.stat().st_size}B | txt={tsize}B | sha256={sha}")


if __name__ == "__main__":
    main()
