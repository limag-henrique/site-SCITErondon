"""Rebuild aggregate TEA tables with python -m analysis.reproduce."""
import argparse
from pathlib import Path
from html import escape
import numpy as np
import pandas as pd
from scipy.optimize import linprog, minimize
from . import regenerate_analysis as ra

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "research"
SOURCE = HERE / "public_analytic_data.csv"


def contrasts(rows):
    data = pd.DataFrame(rows)
    for group, column in (("A", "event"), ("B", "door")):
        data["n_" + group] = data.pop(column + "_n")
        data["count_" + group] = (data["n_" + group] * data.pop(column + "_proportion")).round().astype(int)
    for field in ("difference", "ci_low", "ci_high"):
        data[field + "_pp"] = data.pop(field) * 100
    return data.set_index("outcome")


def diagnostics(sample, outcome):
    x, _ = ra._design_matrix(sample)
    y = sample[outcome].to_numpy(float)
    # Any positive margin, with all others nonnegative, indicates separation.
    signed = x * (2*y - 1)[:, None]
    lp = linprog(-signed.sum(axis=0), A_ub=-signed, b_ub=np.zeros(len(y)), bounds=(-1, 1))
    if not lp.success:
        raise RuntimeError(lp.message)
    separation = "none"
    if lp.fun < -1e-7:
        feasible = linprog(np.zeros(x.shape[1]), A_ub=-signed, b_ub=-np.ones(len(y)), bounds=(None, None))
        if feasible.status not in (0, 2):
            raise RuntimeError(feasible.message)
        separation = "complete" if feasible.success else "quasi"
    # Exploratory ridge fit on the same design. Leave the intercept unpenalized.
    def objective(beta):
        z = x @ beta
        penalty = beta.copy()
        penalty[0] = 0
        loss = np.logaddexp(0, z).sum() - y @ z + .5 * (penalty @ penalty)
        return loss, x.T @ (1 / (1 + np.exp(-z)) - y) + penalty

    ridge = minimize(objective, np.zeros(x.shape[1]), jac=True, method="BFGS")
    if not ridge.success:
        raise RuntimeError(ridge.message)
    estimates = []
    for key in sample.interviewer.unique():
        sub = sample[sample.interviewer != key]
        design, _ = ra._design_matrix(sub)
        beta, ok = ra._fit_logit(design, sub[outcome].to_numpy(float))
        if ok and np.linalg.matrix_rank(design) == design.shape[1]:
            estimates.append(np.exp(beta[1]))
    counts = sample.groupby("interviewer")[outcome].agg(["sum", "count"])
    events = counts["sum"]
    return dict(ridge_or=np.exp(ridge.x[1]), separation=separation, sparse_interviewers=int((np.minimum(events, counts["count"]-events)<5).sum()),
                loo_converged=len(estimates), loo_or_min=min(estimates, default=None),
                loo_or_max=max(estimates, default=None))


def export(data, name):
    data.rename(index={"septic":"fossa_reported"}).to_csv(OUT / name,float_format="%.10g")


def models(first, studies):
    common = first.dropna(subset=["territory", "interviewer", "submission_hour"])
    out = contrasts(studies["study_1"]["comparisons"])
    complete = contrasts(ra._study_1(common)["comparisons"]).add_prefix("cc_")
    out = out.join(complete.drop(columns=["cc_p", "cc_q", "cc_label", "cc_cramers_v"]))
    adjusted = pd.DataFrame(studies["study_2"]["results"]).set_index("outcome")
    out = out.join(adjusted.drop(columns="label").add_prefix("adj_"))
    cr = pd.read_csv(HERE / "cluster_sensitivity.csv").set_index("outcome")
    if not np.allclose(cr.loc[out.index, "t17_p"], out.adj_p, atol=2e-6):
        raise ValueError("R and Python results differ")
    out = out.join(cr[["satt_df", "satt_p", "satt_q_bh", "cr2_ci_low", "cr2_ci_high"]])
    for key in out.index:
        sample = common.dropna(subset=[key])
        simple = ra._cluster_logit(sample, key, adjusted=False)
        for field in ("or", "ci_low", "ci_high"):
            out.loc[key, "cc_" + field] = simple[field]
        for name, value in diagnostics(sample, key).items():
            out.loc[key, name] = value
        out.loc[key, "excluded_valid_n"] = first[key].count() - len(sample)
        out.loc[key, "excluded_positive"] = first[key].sum() - sample[key].sum()
    out["interpretation"] = np.where(out.adj_converged, "sensitivity only", "unstable - iteration limit")
    export(out, "A.csv")


def geography(first, july, workbook):
    raw = pd.read_excel(workbook)
    times = pd.to_datetime(raw["_submission_time"])
    records = raw[times.dt.strftime("%Y-%m") == "2026-07"]
    municipality = records.iloc[:, 2]
    local = municipality.map(ra.normalize_text).str.contains("montalvania")
    derived = ra._derive(records, times.loc[records.index])
    cols = [key for key, _ in ra.STUDY_1_OUTCOMES] + ["garden", "municipal_trash", "news_other"]
    np.testing.assert_allclose(derived[cols], july[cols], equal_nan=True)
    parts = []
    for mask in (local, local | municipality.isna()):
        subset = derived[mask]
        part = contrasts(ra._study_3(first, subset)["comparisons"])
        part["july_records"] = len(subset)
        parts.append(part)
    assert [len(records[local]), len(records[local | municipality.isna()])] == [75, 82]
    export(pd.concat(parts),"B_geography.csv")


def plot(data):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="870" viewBox="0 0 940 870" role="img" aria-labelledby="title desc">',
           '<title id="title">Julho menos janeiro, em pontos percentuais</title>',
           '<desc id="desc">Diferenças entre proporções de respostas válidas. Consulte B.csv para contagens e intervalos.</desc>',
           '<rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#133648" font-size="16">',
           '<text x="24" y="36" font-size="23" font-weight="bold">O que mudou nas respostas entre janeiro e julho?</text>',
           '<text x="24" y="65">Julho menos janeiro, em pontos percentuais. As pessoas consultadas podem ter mudado.</text>']
    for tick in range(-15, 16, 5):
        x = 635 + tick*14
        color = "#183d52" if tick == 0 else "#d5e1e4"
        svg.append(f'<path d="M{x} 105v735" stroke="{color}"/><text x="{x}" y="98" text-anchor="middle">{tick}</text>')
    for j, row in enumerate(data.sort_values("difference_pp",ascending=False).itertuples()):
        y = 126+j*32
        delta = row.difference_pp
        x = 635 + delta*14
        label = row.label if row.Index != "septic" else "Fossa (tipo não informado)"
        svg.append(f'<text x="24" y="{y}">{escape(label)}</text><path d="M635 {y-5}H{x}" stroke="#147667" stroke-width="9"/><text x="910" y="{y}" text-anchor="end">{delta:+.2f}</text>')
    (OUT/"B.svg").write_text("\n".join(svg+["</g></svg>"]),encoding="utf8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workbook", type=Path, help="Private source for geographic checks only")
    args = parser.parse_args()
    frame = pd.read_csv(SOURCE)
    first, july = [frame[frame.wave==w] for w in ("janeiro_2026", "julho_2026")]
    studies = ra.regenerate(SOURCE, HERE / "results.json")["studies"]
    models(first, studies)
    profile = contrasts(studies["study_3"]["comparisons"])
    export(profile,"B.csv")
    plot(profile)
    if args.workbook:
        geography(first, july, args.workbook)
    print("A, B and results.json regenerated. R output checked against Python t tests.")


if __name__ == "__main__":
    main()
