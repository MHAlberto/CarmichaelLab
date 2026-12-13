"""Build and execute Notebook 13: Iteration 002 Expanded Analysis (8.04M rows, 12 models, 12 mini-properties)."""
from __future__ import annotations

from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

ML_ROOT = Path(r"c:\Users\Mario\Desktop\Proyectos\Conjetura\CarmichaelLab\ML")


def main() -> None:
    nb = nbf.v4.new_notebook()
    cells = [
        nbf.v4.new_markdown_cell(
            "# 13. PomeranceML — Iteración 002 (`ML-EXP-002`)\n\n"
            "Escalamiento a **8,046,904** evaluaciones exactas completas ($1 \\le n \\le 5\\times 10^6$ en Dataset A; "
            "$a \\le 5\\times 10^6$, i.e. $n = a^2 \\le 2.5\\times 10^{13}$ en Dataset B; y 25,000 soportes con familias adversariales de primos seguros en Dataset C), "
            "**12 modelos ML** (incluyendo $\\tau_{\\text{even}}(\\varphi(n))$, Quantile GBDT, MLP, Lasso, GAM Splines y optimización LP de envolvente inferior exacta) "
            "y **12 mini-propiedades aritméticas**."
        ),
        nbf.v4.new_code_cell(
            "import json\nfrom pathlib import Path\nimport pandas as pd\nfrom IPython.display import Image, display\n\n"
            "ML = Path(r'c:\\Users\\Mario\\Desktop\\Proyectos\\Conjetura\\CarmichaelLab\\ML')\n"
            "ds = json.loads((ML / 'data/metadata/datasets_summary.json').read_text(encoding='utf-8'))\n"
            "mp = json.loads((ML / 'reports/mini_properties_v2.json').read_text(encoding='utf-8'))\n"
            "md = json.loads((ML / 'reports/models_v2_summary.json').read_text(encoding='utf-8'))\n"
            "print('Datasets summary:')\n"
            "for k, v in ds.items():\n"
            "    print(f\"  {k}: complete={v['rows_complete']:,}, incomplete={v['rows_incomplete']:,}, sympy={v['validated_vs_sympy'] - v['mismatches']}/{v['validated_vs_sympy']}, minF={v['min_failure_count']}, maxF={v['max_failure_count']}\")"
        ),
        nbf.v4.new_markdown_cell("## 1. Batería de 12 Mini-Propiedades (`ML-PROP-01` .. `ML-PROP-12`)"),
        nbf.v4.new_code_cell(
            "print('P1 — Disección de a=442082 (refutación de ML-HYP-002 irrestricta):')\n"
            "print(json.dumps(mp['P1_odd_prime_insertion']['a_442082_dissection'], indent=2))\n"
            "print('\\nP2 — G(a^2) == first_missing_prime(a):', mp['P2_G_equals_first_missing_prime'])\n"
            "print('\\nP3 — E(n) == 0 (primos de Fermat):', mp['P3_zero_external_witnesses'])\n"
            "print('\\nP4 — F(n) == 1:', mp['P4_F_equals_1_uniqueness'])\n"
            "print('\\nP7 — tau_even(phi(n)):', mp['P7_tau_even_phi'])\n"
            "print('\\nP10 — Primera ruptura del prefijo primo incondicional:', mp['P10_unconditional_prefix_chain']['first_break'])\n"
            "print('  Longitud del prefijo incondicional:', mp['P10_unconditional_prefix_chain']['consecutive_forced_prefix_length'])\n"
            "print('\\nP11 — Violaciones F(a^2) < omega(a) hasta 5M:', mp['P11_F_lt_omega_violations']['total_violations_up_to_5M'])"
        ),
        nbf.v4.new_markdown_cell("## 2. Suite Ampliada de 12 Modelos ML y Envolvente Inferior Exacta (`M12`)"),
        nbf.v4.new_code_cell(
            "rows = []\n"
            "for name, key, subkey in [\n"
            "    ('M01 Linear', '01_linear_regression', None),\n"
            "    ('M02 Poly2', '02_polynomial_deg2', None),\n"
            "    ('M03 Tree d4', '03_decision_tree_d4', None),\n"
            "    ('M04 RF', '04_random_forest', None),\n"
            "    ('M05 CatBoost', '05_catboost_shap', None),\n"
            "    ('M07 Symb(4t tau_even)', '07_symbolic_regression_laws', '4term_tau_even_omega'),\n"
            "    ('M09 MLP', '09_mlp_neural_net', None),\n"
            "    ('M11 GAM Spline', '11_gam_spline_regression', None),\n"
            "]:\n"
            "    d = md['models'][key][subkey] if subkey else md['models'][key]\n"
            "    rows.append({\n"
            "        'Model': name,\n"
            "        'B-Large R2_log': round(d['test_large']['r2_log'], 4),\n"
            "        'B-Large MAE': round(d['test_large']['mae_raw'], 2),\n"
            "        'OOD(C) R2_log': round(d['ood_C']['r2_log'], 4),\n"
            "        'OOD(C) R2_raw': round(d['ood_C']['r2_raw'], 4),\n"
            "    })\n"
            "display(pd.DataFrame(rows))\n"
            "print('\\nM12 Exact Lower-Envelope LP Bound:')\n"
            "print(json.dumps(md['models']['12_exact_lower_envelope_lp'], indent=2))"
        ),
        nbf.v4.new_code_cell(
            "display(Image(filename=str(ML / 'figures/fig06_model_comparison_v2.png')))\n"
            "display(Image(filename=str(ML / 'figures/fig07_lower_envelope_v2.png')))"
        ),
    ]
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    out_nb = ML_ROOT / "notebooks" / "13_iteration_002_expanded.ipynb"
    nbf.write(nb, out_nb)
    client = NotebookClient(nb, timeout=180, kernel_name="python3")
    client.execute()
    nbf.write(nb, out_nb)
    print(f"Executed and saved {out_nb}")


if __name__ == "__main__":
    main()
