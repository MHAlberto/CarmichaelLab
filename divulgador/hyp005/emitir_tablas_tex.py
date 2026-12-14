"""Generate machine-verified LaTeX tables from datos_hyp005.json for tratado_hyp005.tex."""
from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\divulgador\hyp005")


def tex_fac(s: str) -> str:
    return s.replace(" * ", r" \cdot ")


def main() -> None:
    d = json.loads((OUT_DIR / "datos_hyp005.json").read_text(encoding="utf-8"))
    lines = []

    # Table 1: HYP-005 minimal certificates for odd primes 3 <= q <= 47 and a in {2,3,4,5,6,7}
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Certificados mínimos exactos $p_{\min}(q,a)$ en el régimen corto ($k < q^a$) para \texttt{HYP-005}, con $q \in [3, 47]$ y $a \in \{2, 3, 4, 5, 6, 7\}$. Obsérvese cómo los exponentes pares $a = 4, 6$ coinciden sistemáticamente con sus predecesores impares $a = 3, 5$ (\texttt{LEM-038}).}")
    lines.append(r"\label{tab:hyp005-matriz}")
    lines.append(r"\begin{tabular}{rrrrrrr}")
    lines.append(r"\toprule")
    lines.append(r"$q$ & $a=2$ ($j=1$) & $a=3$ ($j=2$) & $a=4$ ($j=2$) & $a=5$ ($j=3$) & $a=6$ ($j=3$) & $a=7$ ($j=4$) \\")
    lines.append(r"\midrule")
    for row in d["table_qa_small"]:
        q = row["q"]
        if q > 47:
            break
        vals = []
        for a in ("2", "3", "4", "5", "6", "7"):
            c = row["exponents"][a]
            vals.append(f"${c['p']:,}$".replace(",", r"\,"))
        lines.append(f"${q}$ & " + " & ".join(vals) + r" \\")
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 2: Detailed factorization of minimal certificates for q in {3, 5, 7, 11, 13, 17, 19} and a in {2, 3, 5}
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Anatomía completa ($p-1 = q^j k$, techo de potencias primas $B(p-1)$ e intervalo cubierto $[a_{\min}, 2j]$ según \texttt{LEM-038}) para los certificados mínimos de $q \in \{3, 5, 7, 11, 13, 17, 19\}$ y $a \in \{2, 3, 5\}$.}")
    lines.append(r"\label{tab:hyp005-anatomia}")
    lines.append(r"\begin{tabular}{rrrrlrrr}")
    lines.append(r"\toprule")
    lines.append(r"$q$ & $a$ & $q^a$ & $p_{\min}$ & Factorización de $p_{\min}-1$ & $B(p_{\min}-1)$ & $k$ & Intervalo $[a_{\min}, 2j]$ \\")
    lines.append(r"\midrule")
    for row in d["table_qa_small"]:
        q = row["q"]
        if q not in (3, 5, 7, 11, 13, 17, 19):
            continue
        for a in ("2", "3", "5"):
            c = row["exponents"][a]
            lo, hi = c["a_interval"]
            lines.append(
                f"${q}$ & ${a}$ & ${c['Q']:,}$ & ${c['p']:,}$ & ${tex_fac(c['p_minus_1_fac'])}$ & ${c['B']:,}$ & ${c['k']}$ & $[{lo}, {hi}]$ \\\\"
                .replace(",", r"\,")
            )
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 3: Short-regime certificate counts in a=2 for 3 <= q <= 97
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Abundancia de primos certificadores en el régimen corto ($k < q^2$, $2\mid k$, $q \nmid k$) para el caso crítico $a = 2$ de \texttt{HYP-005}, con $3 \le q \le 97$.}")
    lines.append(r"\label{tab:a2-abundancia}")
    lines.append(r"\begin{tabular}{rrrrr|rrrrr}")
    lines.append(r"\toprule")
    lines.append(r"$q$ & $q^2$ & \#Cert. & $k_{\min}$ & $p_{\min}$ & $q$ & $q^2$ & \#Cert. & $k_{\min}$ & $p_{\min}$ \\")
    lines.append(r"\midrule")
    sub = [x for x in d["a2_counts_200"] if x["q"] <= 97]
    half = (len(sub) + 1) // 2
    for i in range(half):
        l = sub[i]
        left = f"${l['q']}$ & ${l['Q']}$ & ${l['short_certs']}$ & ${l['min_k']}$ & ${l['min_p']}$"
        if i + half < len(sub):
            r = sub[i + half]
            right = f"${r['q']}$ & ${r['Q']}$ & ${r['short_certs']}$ & ${r['min_k']}$ & ${r['min_p']}$"
        else:
            right = " & & & & "
        lines.append(f"{left} & {right} \\\\")
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 4: Hardest primes in a=2 (q <= 10,000) and a=3 (q <= 5,000)
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Los 8 primos más exigentes (mayor $k_{\min}$) en el barrido exhaustivo de \texttt{HYP-005}: izquierda $a=2$ ($1\,228$ primos impares $q \le 10\,000$, $0$ fallos); derecha $a=3$ ($668$ primos impares $q \le 5\,000$, $0$ fallos).}")
    lines.append(r"\label{tab:hyp005-dificiles}")
    lines.append(r"\begin{tabular}{rrrr|rrrr}")
    lines.append(r"\toprule")
    lines.append(r"\multicolumn{4}{c|}{Caso $a=2$ ($q \le 10\,000$, $0$ fallos)} & \multicolumn{4}{c}{Caso $a=3$ ($q \le 5\,000$, $0$ fallos)} \\")
    lines.append(r"$q$ & $k_{\min}$ & $k_{\min}/q$ & $p_{\min}$ & $q$ & $k_{\min}$ & $k_{\min}/q$ & $p_{\min}$ \\")
    lines.append(r"\midrule")
    h2 = d["a2_scan_10k"]["hardest_by_k"][:8]
    h3 = d["a3_scan_5k"]["hardest_by_k"][:8]
    for i in range(8):
        x2, x3 = h2[i], h3[i]
        l = f"${x2['q']:,}$ & ${x2['k']}$ & ${x2['k_over_q']:.4f}$ & ${x2['p']:,}$".replace(",", r"\,")
        r = f"${x3['q']:,}$ & ${x3['k']}$ & ${x3['k_over_q']:.4f}$ & ${x3['p']:,}$".replace(",", r"\,")
        lines.append(f"{l} & {r} \\\\")
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 5: Product-regime admissible certificates for a=2 (k >= q^2, B(k) < q^2)
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Certificadores de \emph{régimen de productos admisibles} para $a=2$: multiplicadores pares $k \ge q^2$ con $q \nmid k$ pero $B(k) < q^2$, tales que $p = 1 + qk$ es primo y sigue satisfaciendo $(p-1)\mid \operatorname{mcm}(1,\dots,q^2-1)$ y $q^2 \mid (p-1)^2$.}")
    lines.append(r"\label{tab:hyp005-productos}")
    lines.append(r"\begin{tabular}{rrrlrr}")
    lines.append(r"\toprule")
    lines.append(r"$q$ & $q^2$ & $k > q^2$ & Factorización de $k$ & $B(k) < q^2$ & Primo $p = 1 + qk$ \\")
    lines.append(r"\midrule")
    for blk in d["product_regime_a2"]:
        for ex in blk["examples"][:4]:
            lines.append(
                f"${ex['q']}$ & ${ex['Q']}$ & ${ex['k']:,}$ & ${tex_fac(ex['k_fac'])}$ & ${ex['B']}$ & ${ex['p']:,}$ \\\\"
                .replace(",", r"\,")
            )
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 6: FAIL-006 explicit primes killing fixed multiplier lists 1..K simultaneously for all j >= 1
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Construcción explícita de \texttt{FAIL-006} (\texttt{LEM-015}): el menor primo $q \equiv 1 \pmod{(K+1)!}$ aniquila simultáneamente todos los candidatos $1 + kq^j$ para $1 \le k \le K$ y \emph{todo} $j \ge 1$, pues $(k+1) \mid (1 + kq^j)$.}")
    lines.append(r"\label{tab:fail006}")
    lines.append(r"\begin{tabular}{rrrl}")
    lines.append(r"\toprule")
    lines.append(r"$K$ & $(K+1)!$ & Menor primo $q \equiv 1 \pmod{(K+1)!}$ & Divisibilidad forzada en $j=1$ ($k=1,2,\dots$) \\")
    lines.append(r"\midrule")
    for ex in d["fail006_constructions"]:
        def fi(x: int) -> str:
            return f"{x:,}".replace(",", r"\,")
        kills = ", ".join(f"$({k['divisor']})\\mid {fi(k['val_j1'])}$" for k in ex["sample_kills"][:3])
        lines.append(f"${ex['K']}$ & ${fi(ex['factorial'])}$ & ${fi(ex['smallest_q'])}$ & {kills} \\\\")
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    lines.append("")

    # Table 7: LEM-038 simultaneous coverage intervals for q in {3, 5, 7}
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering\footnotesize")
    lines.append(r"\caption{Ejemplos exactos del criterio de cobertura simultánea \texttt{LEM-038}: un primo $p$ certifica \texttt{HYP-005} para todos los exponentes enteros $a$ en el intervalo $[a_{\min}, 2j]$ donde $q^{a_{\min}} > B(p-1)$ y $j = v_q(p-1)$.}")
    lines.append(r"\label{tab:lem038-ejemplos}")
    lines.append(r"\begin{tabular}{rrlrrrrl}")
    lines.append(r"\toprule")
    lines.append(r"$q$ & $p$ & Factorización de $p-1$ & $j=v_q(p-1)$ & $B(p-1)$ & $a_{\min}$ & $2j$ & Exponentes cubiertos \\")
    lines.append(r"\midrule")
    for blk in d["lem38_intervals"]:
        for ex in blk["examples"][:6]:
            cov = ", ".join(str(x) for x in ex["covered"]) if ex["covered"] else r"$\varnothing$"
            lines.append(
                f"${ex['q']}$ & ${ex['p']}$ & ${tex_fac(ex['p_minus_1_fac'])}$ & ${ex['j']}$ & ${ex['B']}$ & ${ex['a_min']}$ & ${ex['a_max']}$ & {cov} \\\\"
            )
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")

    out_tex = OUT_DIR / "tablas_hyp005.tex"
    out_tex.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_tex} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
