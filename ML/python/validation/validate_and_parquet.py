"""Independent SymPy validation + CSV -> Apache Parquet conversion + samples & metadata."""
from __future__ import annotations

import json
from pathlib import Path
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import sympy


ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")


def sympy_pomerance_exact(n: int) -> dict:
    """Independent reference implementation using SymPy."""
    fac = sympy.factorint(n) if n > 1 else {}
    phi = int(sympy.totient(n))
    divs = sympy.divisors(phi)
    cands = [d + 1 for d in divs if sympy.isprime(d + 1)]
    w_ext = [p for p in cands if fac.get(p, 0) == 0]
    w_int = [p for p in cands if fac.get(p, 0) == 1]
    w = sorted(w_ext + w_int)
    return {
        "phi": str(phi),
        "candidate_prime_count": len(cands),
        "failure_count": len(w),
        "external_failure_count": len(w_ext),
        "internal_failure_count": len(w_int),
        "first_failure_prime": w[0] if w else 0,
        "last_failure_prime": w[-1] if w else 0,
        "satisfies_pomerance": int(len(w) == 0),
    }


def validate_df_against_sympy(df: pd.DataFrame, file_name: str, sample_size: int = 200) -> dict:
    comp = df[df["computation_complete"] == 1]
    # Pick first 30 rows + deterministic sample of rows where n <= 10^12 (fast for SymPy)
    small_mask = comp["n"].str.len() <= 12
    sub = comp[small_mask]
    head_idx = list(sub.index[:30])
    extra = sub.iloc[30:].sample(n=min(sample_size - len(head_idx), max(0, len(sub) - 30)), random_state=42) if len(sub) > 30 else sub.iloc[0:0]
    check_df = pd.concat([sub.loc[head_idx], extra])

    mismatches = 0
    for _, row in check_df.iterrows():
        n = int(row["n"])
        ref = sympy_pomerance_exact(n)
        for k, v in ref.items():
            got = str(row[k]) if isinstance(v, str) else int(row[k])
            if got != v:
                mismatches += 1
                print(f"MISMATCH n={n} col={k}: rust={got} vs sympy={v}")
                break

    # Full structural support/totient integrity check for Dataset C (all rows, including n > 10^12!)
    structural_errors = 0
    if file_name.lower() == "dataset_c.csv":
        import math
        for _, row in df.iterrows():
            factors = [tuple(map(int, x.split("^"))) for x in row["support"].split("*") if x]
            sup = [p for p, _ in factors]
            if not sup or len(sup) != len(set(sup)) or not all(sympy.isprime(p) and e == 2 for p, e in factors):
                structural_errors += 1
                continue
            a_exp = math.prod(sup)
            n_exp = a_exp * a_exp
            phi_exp = math.prod(p * (p - 1) for p in sup)
            if str(a_exp) != row["a"] or str(n_exp) != row["n"] or str(phi_exp) != row["phi"]:
                structural_errors += 1
    return {
        "file": file_name,
        "rows_total": int(len(df)),
        "rows_complete": int(len(comp)),
        "rows_incomplete": int(len(df) - len(comp)),
        "validated_vs_sympy": int(len(check_df)),
        "mismatches": mismatches,
        "structural_support_errors": structural_errors,
        "min_failure_count": int(comp["failure_count"].min()) if len(comp) else None,
        "max_failure_count": int(comp["failure_count"].max()) if len(comp) else None,
        "pomerance_hits": int(comp["satisfies_pomerance"].sum()) if len(comp) else 0,
    }


def csv_to_parquet_and_sample(tag: str, raw_csv: Path) -> dict:
    out_parquet = ML_ROOT / "data" / "processed" / f"dataset_{tag.lower()}.parquet"
    sample_csv = ML_ROOT / "data" / "samples" / f"dataset_{tag.lower()}_sample.csv"
    out_parquet.parent.mkdir(parents=True, exist_ok=True)
    sample_csv.parent.mkdir(parents=True, exist_ok=True)

    str_cols = {
        "dataset": str,
        "family": str,
        "n": str,
        "a": str,
        "phi": str,
        "radical": str,
        "tail_factor": str,
        "sigma": str,
        "support": str,
        "witnesses": str,
    }
    df = pd.read_csv(raw_csv, dtype=str_cols, keep_default_na=False)
    table = pa.Table.from_pandas(df, preserve_index=False)
    pq.write_table(table, out_parquet, compression="snappy")

    # Save 500-row reproducible sample (first 100 + 400 sampled)
    if len(df) <= 500:
        sample_df = df
    else:
        sample_df = pd.concat([df.iloc[:100], df.iloc[100:].sample(n=400, random_state=42)])
    sample_df.to_csv(sample_csv, index=False)

    stats = validate_df_against_sympy(df, raw_csv.name, sample_size=200)
    stats["parquet_bytes"] = out_parquet.stat().st_size
    stats["sample_rows"] = len(sample_df)
    return stats


def main() -> None:
    import sys
    meta_out = ML_ROOT / "data" / "metadata" / "datasets_summary.json"
    summary = json.loads(meta_out.read_text(encoding="utf-8")) if meta_out.exists() else {}
    tags = [t.lower() for t in sys.argv[1:]] if len(sys.argv) > 1 else ["a", "b", "c"]
    for tag in tags:
        raw = ML_ROOT / "data" / "raw" / f"dataset_{tag}.csv"
        if raw.exists():
            print(f"Validating & converting Dataset {tag.upper()} ({raw.name})...")
            summary[tag.upper()] = csv_to_parquet_and_sample(tag, raw)
            print(json.dumps(summary[tag.upper()], indent=2))
    meta_out.parent.mkdir(parents=True, exist_ok=True)
    meta_out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Saved metadata to {meta_out}")


if __name__ == "__main__":
    main()
