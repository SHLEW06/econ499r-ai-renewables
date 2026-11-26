#!/usr/bin/env python3
"""Figures and display tables for prompts/11_fang_focus.md (EXPERIMENTS.md section 15).

Usage: python3 code/python/11_fang_focus_tables.py <date YYYY-MM-DD>

Reads  results/<date>/fang_focus/tables/{ff_results,g3_dml,f1_distributed_lags}.csv
Writes results/<date>/fang_focus/figures/{g5_p1_ladder,e_primary_forest,f1_distributed_lags}.png
       results/<date>/fang_focus/tables/{t_bridge,t_primary,t_families}.csv (display tables)
Single-series forest plots: blue #2a78d6 points and 95% CI whiskers, grey zero line, N on every row.
"""
import sys, os
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, GREY, INK, MUTED = "#2a78d6", "#9a9a9a", "#1f1f1f", "#5f5f5f"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#c8c8c8", "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False})


def forest(df, title, xlabel, path, width=7.2):
    df = df.reset_index(drop=True)
    h = 0.42 * len(df) + 1.1
    fig, ax = plt.subplots(figsize=(width, h))
    y = np.arange(len(df))[::-1]
    ax.axvline(0, color=GREY, lw=1, zorder=1)
    ax.hlines(y, df.ci_lo, df.ci_hi, color=BLUE, lw=2, zorder=2)
    ax.plot(df.estimate, y, "o", ms=7, color=BLUE, mec="white", mew=1.5, zorder=3)
    ax.set_yticks(y, [f"{l}  (N={int(n)})" for l, n in zip(df.label, df.N)])
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#ececec", lw=0.8, zorder=0)
    ax.set_xlabel(xlabel)
    ax.set_title(title, loc="left", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main(date):
    base = f"results/{date}/fang_focus"
    T, F = f"{base}/tables", f"{base}/figures"
    os.makedirs(F, exist_ok=True)
    r = pd.read_csv(f"{T}/ff_results.csv")
    dml = pd.read_csv(f"{T}/g3_dml.csv")
    # ---- G5 ladder (P1) ----
    lab = {"1-fang6": "Fang spec: AI(t), state FE", "2-trend": "+ linear trend", "3-yearFE": "+ year FE", "4-lag": "+ AI(t-1)",
           "5-allcontrols": "+ all controls, clustered", "6-statetrends": "+ state trends"}
    g5 = r[r.block == "G5"].copy(); g5["label"] = g5.spec.map(lab)
    e = dml[(dml.test == "P1") & (dml.method == "DML-ensemble")].rename(columns={"theta": "estimate"}).assign(label="DML (ensemble, first differences)")
    g5 = pd.concat([g5[["label", "estimate", "ci_lo", "ci_hi", "N"]], e[["label", "estimate", "ci_lo", "ci_hi", "N"]]])
    forest(g5, "P1: AI power index (A7) and ln wind + solar generation", "Coefficient on A7 (log points per index unit), 95% CI", f"{F}/g5_p1_ladder.png")
    # ---- primary forest: P1-P3 with A7 and A1, versions a, b, c ----
    vl = {"a-all": "(a) all controls", "b-fang": "(b) Fang controls", "c-noEP": "(c) no energy price"}
    rows = []
    for ai, an in (("A7power", "A7"), ("A1post", "A1")):
        for p, yl in (("P1", "wind+solar gen"), ("P2", "ET"), ("P3", "gas gen")):
            for v, vlab in vl.items():
                x = r[(r.block == "E") & (r.ai == ai) & (r.spec == f"{p}-{v}")]
                if len(x):
                    rows.append(x.iloc[0].to_dict() | {"label": f"{p} {an} -> {yl}: {vlab}"})
    pf = pd.DataFrame(rows)
    forest(pf, "Primary tests P1-P3 (AI at t-1, year FE)", "Coefficient, 95% CI", f"{F}/e_primary_forest.png", width=7.8)
    pf[["label", "estimate", "se", "pval", "qval", "ci_lo", "ci_hi", "N", "n_areas", "note"]].to_csv(f"{T}/t_primary.csv", index=False)
    # ---- distributed-lag sums ----
    dl = r[(r.block == "F1") & (r.spec == "DL-sum")].copy()
    dl["label"] = dl.ai.str.replace("A1post", "A1 postings").str.replace("A2jobs", "A2 DC jobs").str.replace("A7power", "A7 power index") + " -> " + dl.outcome
    forest(dl, "F1 delays: sum of AI coefficients at t, t-1, t-2, t-3", "Cumulative coefficient, 95% CI", f"{F}/f1_distributed_lags.png")
    # ---- display tables ----
    a = r[r.block == "A"][["ai", "spec", "ctrlset", "term", "estimate", "se", "pval", "N"]]
    a.to_csv(f"{T}/t_bridge.csv", index=False)
    fam = r[r.family.notna() & ~r.spec.str.startswith("leadrule")].groupby("family").agg(tests=("tag", "size"), min_p=("pval", "min"), min_q=("qval", "min"),
                                                                                         n_q_below_010=("qval", lambda s: int((s < 0.10).sum()))).reset_index()
    fam.to_csv(f"{T}/t_families.csv", index=False)
    print(fam.to_string())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
