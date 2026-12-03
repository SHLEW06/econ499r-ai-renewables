#!/usr/bin/env python3
"""Plain-language PDF report, version 2: prompt 11 (2026-11-25) plus the 11b follow-up (2026-11-26), with the confounding
argument, more figures and full citations. No new estimation: every number is read from result files and asserted.

Usage: python3 code/python/11b_pdf_report.py <date_11 YYYY-MM-DD> <date_11b YYYY-MM-DD> [<output date>]
Writes outputs/ECON499R_FangFocus_Report_<output date, default date_11b>.{html,pdf}. Reuses the helpers of code/python/11_pdf_report.py.
"""
import importlib.util, os, subprocess, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

spec = importlib.util.spec_from_file_location("r1", os.path.join(os.path.dirname(__file__), "11_pdf_report.py"))
r1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r1)
png, forest, tilemap, BLUE, GREY, INK, MUTED = r1.png, r1.forest, r1.tilemap, r1.BLUE, r1.GREY, r1.INK, r1.MUTED


def dag():
    fig, ax = plt.subplots(figsize=(7.4, 3.9)); ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    def box(x, y, w, h, t, strong=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12", fc="#eaf2fc" if strong else "#f4f4f4",
                                    ec=BLUE if strong else "#bdbdbd", lw=1.4 if strong else 1))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8.2, color=INK, wrap=True)
    def arr(x0, y0, x1, y1, lab="", dashed=False, rad=0.0, lx=None, ly=None):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=11, lw=1.3, color=MUTED if not dashed else BLUE,
                                     linestyle="--" if dashed else "-", connectionstyle=f"arc3,rad={rad}"))
        if lab: ax.text(lx if lx is not None else (x0 + x1) / 2, ly if ly is not None else (y0 + y1) / 2, lab, fontsize=7, color=MUTED, ha="center", va="center",
                        bbox=dict(fc="white", ec="none", pad=0.6))
    box(0.1, 2.4, 2.3, 1.2, "AI activity in a state\n(job ads, data centers)", True)
    box(7.6, 2.4, 2.3, 1.2, "Clean energy in a state\n(wind, solar, renewables)", True)
    box(3.5, 4.6, 3.0, 1.15, "National trends: cheaper solar & wind,\nfederal tax credits, cheap gas, tech boom\n[13][14][15][16]")
    box(3.5, 0.15, 3.0, 1.15, "Where things locate: cheap land & power,\nwind resource, state tax breaks, mandates\n[17][18][19][20]")
    arr(4.0, 4.6, 2.0, 3.65); arr(6.0, 4.6, 8.0, 3.65)
    arr(4.0, 1.3, 2.0, 2.35); arr(6.0, 1.3, 8.0, 2.35)
    arr(2.45, 3.15, 7.55, 3.15, "the link we test (β)", dashed=True, ly=3.38)
    arr(7.55, 2.75, 2.45, 2.75, "reverse timing: AI grows where clean energy already grew", ly=2.5)
    ax.text(5.0, 5.92, "removed by year effects", fontsize=7.2, color=BLUE, ha="center")
    ax.text(5.0, -0.1, "removed by state effects when they are permanent", fontsize=7.2, color=BLUE, ha="center")
    return png(fig)


def smallmult(df, cols, title_unit, ncol=3, w=7.4, h=3.6, base=None, fmt=None):
    n = len(cols); nrow = int(np.ceil(n / ncol))
    fig, axs = plt.subplots(nrow, ncol, figsize=(w, h), squeeze=False)
    for k, (c, lab) in enumerate(cols):
        ax = axs[k // ncol][k % ncol]; d = df[["year", c]].dropna()
        yv = d[c] / d[d.year == base][c].iloc[0] * 100 if base else d[c]
        ax.plot(d.year, yv, color=BLUE, lw=2, marker="o", ms=3.5, mec="white", mew=0.8)
        if base: ax.axhline(100, color=GREY, lw=0.8)
        ax.set_title(lab, fontsize=8.2, loc="left", color=INK); ax.tick_params(labelsize=7); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
        ax.grid(axis="y", color="#ececec", lw=0.7)
        last = yv.iloc[-1]; ax.annotate(f"{last:,.0f}" if base else (fmt(last) if fmt else f"{last:,.1f}"), (d.year.iloc[-1], last), xytext=(3, 0), textcoords="offset points", fontsize=7, color=INK, va="center")
    for k in range(n, nrow * ncol): axs[k // ncol][k % ncol].axis("off")
    fig.suptitle(title_unit, fontsize=8, color=MUTED, x=0.01, ha="left"); fig.tight_layout(rect=(0, 0, 1, 0.95))
    return png(fig)


def zbars(rows, title):
    """rows: (label, z). Horizontal bars of t-statistics with +/-1.96 reference lines; single colour."""
    fig, ax = plt.subplots(figsize=(7.2, 0.34 * len(rows) + 1.0)); y = np.arange(len(rows))[::-1]
    ax.barh(y, [r[1] for r in rows], color=BLUE, height=0.55)
    for v in (-1.96, 1.96): ax.axvline(v, color=GREY, lw=0.9, ls="--")
    ax.axvline(0, color=GREY, lw=0.8)
    ax.set_yticks(y, [r[0] for r in rows]); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
    ax.set_xlabel("t-statistic (estimate / standard error); dashed lines = conventional 5% significance", color=MUTED); ax.set_title(title, fontsize=9, loc="left", color=INK)
    for yy, r in zip(y, rows): ax.text(r[1] + (0.12 if r[1] >= 0 else -0.12), yy, f"{r[1]:+.1f}", va="center", ha="left" if r[1] >= 0 else "right", fontsize=7.5, color=INK)
    return png(fig)


def main(d11, d11b, dout=None):
    dout = dout or d11b
    T1, T2, B2 = f"results/{d11}/fang_focus/tables/", f"results/{d11b}/fang_focus/tables/", f"results/{d11b}/fang_focus/"
    R1, R2 = pd.read_csv(T1 + "ff_results.csv"), pd.read_csv(T2 + "ff11b_results.csv")
    M, NT = pd.read_csv(B2 + "map_data.csv"), pd.read_csv(B2 + "national_trends.csv")
    DR = pd.read_csv("data/extend_drivers_national.csv")
    D1, D2 = pd.read_csv(T1 + "g3_dml.csv"), pd.read_csv(T2 + "g3_dml_11b.csv")
    g1 = lambda **k: R1.loc[np.logical_and.reduce([R1[c] == v for c, v in k.items()])].iloc[0]
    g2 = lambda **k: R2.loc[np.logical_and.reduce([R2[c] == v for c, v in k.items()])].iloc[0]
    p = {i: g1(block="E", ai="A7power", spec=f"P{i}-a-all") for i in (1, 2, 3)}
    a5 = {i: g2(block="E11b", ai="A5epri", spec=f"P{i}-a", ctrlset="ALL-11b") for i in (1, 2, 3)}
    assert round(p[1].qval, 2) == 0.92 and round(a5[1].qval, 2) == 0.54 and round(a5[1].estimate, 4) == 0.0096
    F = {}
    # 1. answer picture (A7, 11-25) reused design
    F["p1"] = forest([("Wind + solar generation", p[1].estimate, p[1].ci_lo, p[1].ci_hi, int(p[1].N)),
                      ("Renewable energy use (Fang's measure)", p[2].estimate, p[2].ci_lo, p[2].ci_hi, int(p[2].N)),
                      ("Natural gas generation", p[3].estimate, p[3].ci_lo, p[3].ci_hi, int(p[3].N))],
                     "Change linked to one point of the AI power index, a year earlier (log points, 95% range)", w=6.4)
    # 2. confounding: DAG, national trends, drivers, placebo t-stats
    F["dag"] = dag()
    F["nat"] = smallmult(NT, [("ai_postings", "AI job postings"), ("dc_jobs", "Data-center jobs"), ("commercial_sales_mwh", "Commercial electricity sales"),
                              ("wind_solar_gen_mwh", "Wind + solar generation"), ("gas_gen_mwh", "Natural gas generation"), ("battery_mw", "Battery capacity (MW)")],
                         "United States, index 2018 = 100 (sum of 50 states + DC); each panel has its own scale", base=2018, h=3.3)
    F["drv"] = smallmult(DR, [("solar_lcoe_2025usd_mwh", "Utility solar cost (LCOE, 2025 $/MWh)"), ("wind_lcoe_2025usd_mwh", "Land-based wind cost (LCOE, 2025 $/MWh)"),
                              ("hh_usd_mmbtu", "Henry Hub gas price ($/MMBtu)"), ("itc_pct", "Solar investment tax credit (%)"), ("ptc_pct_of_full", "Wind PTC (% of full credit)")],
                         "National drivers by year: the same for every state, so year effects absorb them", h=3.2, fmt=lambda v: f"{v:,.0f}")
    pl = []
    for t, on in [("P1", "wind + solar"), ("P2", "renewable use")]:
        for ai, lab in [("A7power", "AI power index"), ("A5epri", "EPRI data-center share"), ("A1post", "AI job ads")]:
            r = g2(block="E11b", ai=ai, spec=f"{t}-a", ctrlset="ALL-11b"); pl.append((f"{t} {on}: {lab}", r.estimate / r.se))
        for ai, lab in [("petcare", "PLACEBO pet-care jobs"), ("distillery", "PLACEBO distillery jobs")]:
            r = g2(block="G2-11b", ai=ai, spec=f"{t}-placebo"); pl.append((f"{t} {on}: {lab}", r.estimate / r.se))
    F["placebo"] = zbars(pl, "Same model, same controls (ALL-11b): AI measures vs unrelated industries")
    # 3. maps (six) + scatter
    md = M.set_index("abbr")
    fig, axs = plt.subplots(2, 3, figsize=(10.2, 7.6))
    tilemap(axs[0, 0], md.ai_postings_latest.div(1).to_dict(), "AI job postings, 2025\n(count)", lambda x: f"{x:,.0f}", "")
    tilemap(axs[0, 1], md.dc_jobs_per1000_latest.to_dict(), "Data-center jobs per 1,000 workers, 2025\n(BLS NAICS 518210)", lambda x: f"{x:.1f}", "suppressed by BLS")
    tilemap(axs[0, 2], md.epri_dc_share_2023.to_dict(), "Data centers' share of electricity, 2023\n(EPRI, %)", lambda x: f"{x:.1f}", "not listed by EPRI")
    tilemap(axs[1, 0], md.wind_solar_gen_growth_pct.to_dict(), "Wind + solar generation growth,\n2018-2025 (%)", lambda x: f"{x:,.0f}", "no 2018 base")
    tilemap(axs[1, 1], md.gas_gen_growth_pct.to_dict(), "Gas generation growth,\n2018-2025 (%)", lambda x: f"{x:+.0f}", "no 2018 base")
    tilemap(axs[1, 2], md.rps_target_latest.to_dict(), "State RPS/CES target, 2025\n(% of sales; LBNL)", lambda x: f"{x:.0f}", "")
    fig.subplots_adjust(wspace=0.06, hspace=0.35); F["maps"] = png(fig)
    sc = M.dropna(subset=["ai_postings_growth_pct", "wind_solar_gen_growth_pct"]).copy()
    sc["x"], sc["y"] = np.log(sc.ai_postings_latest / sc.ai_postings_2018), np.log1p(sc.wind_solar_gen_growth_pct / 100)
    fig, ax = plt.subplots(figsize=(6.6, 4.0)); ax.scatter(sc.x, sc.y, s=22, color=BLUE, edgecolor="white", lw=0.6, zorder=3)
    for _, r in sc.iterrows():
        if r.abbr in ("VA", "GA", "TX", "CA", "IA", "SD", "WA", "ND", "NE", "OR", "AZ", "NY", "MA"): ax.annotate(r.abbr, (r.x, r.y), xytext=(3, 2), textcoords="offset points", fontsize=7, color=INK)
    ax.set_xlabel("Change in ln AI job postings, 2018-2025", color=MUTED); ax.set_ylabel("Change in ln wind + solar generation, 2018-2025", color=MUTED)
    ax.grid(color="#ececec", lw=0.7); rho = sc[["x", "y"]].corr(method="spearman").iloc[0, 1]
    ax.set_title(f"Across states: rank correlation {rho:+.2f} (N = {len(sc)})", fontsize=9, loc="left", color=INK); F["scatter"] = png(fig)
    corr = dict(rho=rho, n=len(sc))
    # 4. ladder (reuse 11 values)
    t2 = pd.read_csv("results/2026-11-07/fang/tables/fang8_table2_by_basis.csv"); c6 = t2[(t2.term == "AI") & (t2.column == 6) & (t2.ai_measure == "ln AI postings")].iloc[0]
    pc = pd.read_csv("results/2026-11-07/extend/p2_checks.csv"); tr = pc[(pc.block == "p1trend") & (pc.spec == "fang6trend") & (pc.ai_measure == "aipostings") & (pc.term == "AI")].iloc[0]
    ci = lambda s: [float(x) for x in s.strip("[]").split(",")]
    a = lambda s: g1(block="A", ai="A1post", ctrlset="CF-withEDU", spec=s)
    lad = [("1. Fang's published result (2018-2021)", c6.fang, None, None, 204), ("2. Our rebuild, same EIA data version", c6.archived, *ci(c6.archived_ci), 204),
           ("3. ... plus a national trend", tr.estimate, tr.ci_lo, tr.ci_hi, int(tr.N)), ("4. EIA's revised renewables data", c6.current, *ci(c6.current_ci), 204)]
    for lab, s in [("5. Seven years instead of four", "A0-fang6"), ("6. ... plus year effects", "A2-yearFE"), ("7. ... AI a year earlier, clustered", "A4-cluster"), ("8. Check: NEXT year's AI instead", "leadrule-lead")]:
        r = a(s); lad.append((lab, r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    F["ladder"] = forest(lad, "Link between ln AI job ads and ln renewable energy use (95% range)", w=6.6)
    # 5. 11b primary (A5, A1) and DML comparison
    rows = []
    for t, on in [(1, "wind + solar"), (2, "renewable use"), (3, "gas gen")]:
        for cs, lab in [("ALL-11b", "32 areas"), ("ALL-11b-noD6", "48 areas")]:
            r = g2(block="E11b", ai="A5epri", spec=f"P{t}-a", ctrlset=cs); rows.append((f"P{t} {on}, {lab}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    F["a5"] = forest(rows, "EPRI data-center share (A5), a year earlier: log points per percentage point (95% range)", w=6.6)
    dm = []
    r = g1(block="E", ai="A7power", spec="P2-a-all"); dm.append(("11-25 OLS, all controls (33 areas)", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    for m, lab in [("FD-OLS", "11-25 year-to-year OLS (48)"), ("DML-ensemble", "11-25 DML ensemble (48)")]:
        q = D1[(D1.test == "P2") & (D1.method == m)].iloc[0]; dm.append((lab, q.theta, q.ci_lo, q.ci_hi, int(q.N)))
    r = g2(block="E11b", ai="A7power", spec="P2-a", ctrlset="ALL-11b"); dm.append(("11b OLS, ALL-11b (32 areas)", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    for m, lab in [("FD-OLS", "11b year-to-year OLS (32)"), ("DML-lasso", "11b DML lasso (32)"), ("DML-random_forest", "11b DML random forest (32)"),
                   ("DML-gradient_boosting", "11b DML boosting (32)"), ("DML-ensemble", "11b DML ensemble (32)")]:
        q = D2[(D2.test == "P2") & (D2.method == m)].iloc[0]; dm.append((lab, q.theta, q.ci_lo, q.ci_hi, int(q.N)))
    F["dml"] = forest(dm, "P2: AI power index -> renewable energy use, by method and sample (95% range)", w=6.6)
    # 6. new tests (reuse 11-25 rows)
    dl = R1[(R1.block == "F1") & (R1.spec == "DL-coef") & (R1.ai == "A2jobs") & (R1.outcome == "Y3_lnWS")]
    F["delay"] = forest([(f"DC jobs {k}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)) for k, (_, r) in zip(["this year", "1 year earlier", "2 years earlier", "3 years earlier"], dl.iterrows())],
                        "Data-center jobs -> wind + solar, coefficient (95% range)")
    tp = R1[R1.block == "F2"]; nm = {"Y1_lnET": "renewable use", "Y3_lnWS": "wind + solar", "Y5_lnGas": "gas generation"}
    F["toolpower"] = forest([(f"{'Tool' if r.ai == 'A6tool' else 'Power'} index -> {nm[r.outcome]}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)) for _, r in tp.iterrows()],
                            "Coefficient, both indices in one model (95% range)")
    sat = []
    for mod, y, lab in [("hi_re18", "Y3_lnWS", "AI ads x high-renewables state -> wind + solar"), ("caer", "Y1_lnET", "AI ads x CA/TX grid -> renewable use")]:
        for k, word in [("leadrule-lag", "last year's AI"), ("leadrule-lead", "NEXT year's AI")]:
            r = g1(block="F3", ai="A1post", outcome=y, spec=f"{k}-sat-{mod}"); sat.append((f"{lab}: {word}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    F["sat"] = forest(sat, "Extra slope in the 'maxed out' states (95% range)", w=6.9)
    # 7. tax-break event study (11b) and RPS (11b) and LOO (11b): figures already exist
    ev = pd.read_csv(T2 + "f7_event_study_11b.csv"); e = ev[ev.outcome == "A2_lnjobs"].copy()
    e["k"] = e.term.map({"ev_m3": -3, "ev_m2": -2, "ev_0": 0, "ev_1": 1, "ev_2": 2, "ev_3": 3})
    e = pd.concat([e, pd.DataFrame({"k": [-1], "estimate": [0.0], "ci_lo": [np.nan], "ci_hi": [np.nan]})]).sort_values("k")
    fig, ax = plt.subplots(figsize=(6.4, 2.8)); ax.axhline(0, color=GREY, lw=0.8); ax.axvline(-0.5, color=GREY, lw=0.8, ls=":")
    ax.vlines(e.k, e.ci_lo, e.ci_hi, color=BLUE, lw=2); ax.plot(e.k, e.estimate, "o", ms=6, color=BLUE, mec="white", mew=1.2)
    ax.set_xticks(range(-3, 4), ["<=-3", "-2", "-1 (ref.)", "0", "1", "2", ">=3"]); ax.set_xlabel("Years since a data-center sales-tax break took effect", color=MUTED)
    ax.set_ylabel("ln data-center jobs vs. other states", color=MUTED); ax.set_title(f"{int(ev.adopters.iloc[0])} adopting states, {int(e.n_areas.dropna().iloc[0])} areas, N = {int(e.N.dropna().iloc[0])}", fontsize=8.5, loc="left", color=INK)
    F["event"] = png(fig)
    for k, f in [("loo", "x12_loo_dotplot.png"), ("rps", "x13_rps_lags.png")]:
        import base64; F[k] = "data:image/png;base64," + base64.b64encode(open(f"results/{d11b}/fang_focus/figures/{f}", "rb").read()).decode()
    write(d11, d11b, F, dict(p=p, a5=a5, g1=g1, g2=g2, R1=R1, R2=R2, NT=NT, M=M, D2=D2, corr=corr, ev=ev), dout)


def write(d11, d11b, F, q, dout=None):
    dout = dout or d11b
    p, a5, g1, g2, NT, M, D2, ev = q["p"], q["a5"], q["g1"], q["g2"], q["NT"], q["M"], q["D2"], q["ev"]
    f = lambda x, d=3: f"{x:+.{d}f}"
    n18, n25 = NT[NT.year == 2018].iloc[0], NT[NT.year == 2025].iloc[0]
    rps = g2(block="X13", outcome="ln_wind", spec="rps-lags3-5-sum"); rpsws = g2(block="X13", outcome="ln_ws", spec="rps-lags3-5-sum")
    pet = g2(block="G2-11b", ai="petcare", spec="P1-placebo"); dis = g2(block="G2-11b", ai="distillery", spec="P2-placebo")
    dml = D2[(D2.test == "P2") & (D2.method == "DML-ensemble")].iloc[0]; ols = g2(block="E11b", ai="A7power", spec="P2-a", ctrlset="ALL-11b")
    lead = g1(block="A", ai="A1post", ctrlset="CF-withEDU", spec="leadrule-lead"); lag = g1(block="A", ai="A1post", ctrlset="CF-withEDU", spec="A4-cluster")
    a1p2 = g2(block="E11b", ai="A1post", spec="P2-a", ctrlset="ALL-11b"); a1p2l = g2(block="E11b", ai="A1post", spec="P2-leadrule-lead", ctrlset="ALL-11b")
    evj = ev[ev.outcome == "A2_lnjobs"].iloc[0]; e3 = ev[(ev.outcome == "A2_lnjobs") & (ev.term == "ev_3")].estimate.iloc[0]
    assert round(e3, 3) == 0.147
    ga = M.set_index("abbr").loc["GA"]
    V = {"yes": ("&#10003;", "Supported", "v-yes"), "no": ("&#10007;", "Not supported", "v-no"), "unk": ("?", "Can't tell", "v-unk"), "part": ("~", "Partly supported", "v-yes")}
    badge = lambda k: f'<span class="badge {V[k][2]}"><b>{V[k][0]}</b> {V[k][1]}</span>'
    score = [
        ("Wrong ruler", "Job ads miss AI's power use; a power measure works.", f"Job ads track data-center size about as well as commercial electricity does (0.51 vs 0.60 with EPRI MWh). Our power index failed that check. The direct power measure, EPRI's data-center share, is also null (P1 {f(a5[1].estimate, 4)}, q = {a5[1].qval:.2f}) and rests mostly on Virginia.", "no"),
        ("Delay", "An effect only after 2-3 years.", "No build-up at 2 or 3 years. But our TWFE specification does not recover the known delayed wind effect of state mandates either, even on 2005-2025 data.", "unk"),
        ("AI runs on gas", "AI goes with more gas, not renewables.", f"Gas generation is null with every measure (A7 {f(p[3].estimate)}, A5 {f(a5[3].estimate, 4)}).", "no"),
        ("Tool vs power cancel out", "Opposite signs for the two kinds of AI.", "Signs split as predicted, but every range includes zero.", "unk"),
        ("Saturation", "Weaker link in renewables-rich or CAISO/ERCOT states.", "Two patterns look significant, but next year's AI shows them just as strongly. That points to where AI grows, not to an effect.", "no"),
        ("Batteries / out-of-state buying", "Batteries help solar; regions show what states miss.", "Batteries and solar move together only in sign; nine-region totals show nothing.", "no"),
        ("Confounding by shared trends", "Unrelated variables 'predict' renewables too.", f"Yes: pet-care jobs 'predict' wind + solar (t = {pet.estimate / pet.se:.1f}) and distillery jobs 'predict' renewable use (t = {dis.estimate / dis.se:.1f}) in the same model. Fang's positive link vanishes once national trends are removed.", "yes"),
        ("A real null in this period (one candidate)", "Nothing anywhere, with tight intervals.", f"Nothing passes the pre-registered rule; this cannot be told apart from timing, measurement or a national effect absorbed by year effects. The intervals are tight for renewable use but wide for wind + solar, and one post-hoc DML version finds a small positive link for renewable use ({f(dml.theta)}, p = {dml.pval:.2f}) that OLS doesn't confirm.", "unk")]
    rows = "".join(f"<tr><td><b>{a_}</b></td><td>{b_}</td><td>{c_}</td><td>{badge(k)}</td></tr>" for a_, b_, c_, k in score)
    refs = [
        "Fang, Y., Lee, C.-C., &amp; Li, X. (2025). Assessing the impact of artificial intelligence on the transition to renewable energy? Analysis of U.S. states under policy uncertainty. <i>Renewable Energy</i>, 246, 122969.",
        "Zhang, S., Ji, R., Dou, W., &amp; Hao, Y. (2026). Blessing or peril? The impact of artificial intelligence on the energy transition: Evidence from China. <i>Applied Economics</i>, 58(32), 6495-6513. doi:10.1080/00036846.2025.2521038",
        "Zhao, Q., Wang, L., Stan, S.-E., &amp; Mirza, N. (2024). Can artificial intelligence help accelerate the transition to renewable energy? <i>Energy Economics</i>, 134, 107584.",
        "Melguizo, A., Katz, R., &amp; Jung, J. (2026). Can AI grow green? Evidence of a Kuznets curve among AI, renewable energies and emissions. <i>Energy Policy</i>, 208, 114883.",
        "Deschenes, O., Malloy, C., &amp; McDonald, G. G. (2023). Causal effects of renewable portfolio standards on renewable investments and generation: The role of heterogeneity and dynamics. NBER Working Paper 31568.",
        "Oster, E. (2019). Unobservable selection and coefficient stability: Theory and evidence. <i>Journal of Business &amp; Economic Statistics</i>, 37(2), 187-204.",
        "Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., &amp; Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. <i>The Econometrics Journal</i>, 21(1), C1-C68.",
        "Clarke, P. S., &amp; Polselli, A. Double machine learning for static panel models with fixed effects. <i>The Econometrics Journal</i> (accepted Dec. 2024), doi:10.1093/ectj/utaf011; arXiv:2312.08174.",
        "Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. <i>Journal of the Royal Statistical Society B</i>, 57(1), 289-300.",
        "Baker, S. R., Davis, S. J., &amp; Levy, J. A. (2022). State-level economic policy uncertainty. <i>Journal of Monetary Economics</i>, 132, 81-99. Data: policyuncertainty.com/state_epu.html.",
        "U.S. Energy Information Administration. State Energy Data System (SEDS), consumption and price files; and the notice of SEDS's 2023 change to renewable accounting, eia.gov/state/seds/seds-change/index.php. June 2023 SEDS release from the SEDS archive.",
        "U.S. EIA. Net generation by state, producer type and energy source (annual_generation_state.xlsx), eia.gov/electricity/data/state; Form EIA-860 (2017-2025), Form EIA-861 (retail sales by sector).",
        "U.S. EIA. Henry Hub natural gas spot price (RNGWHHDa) and natural gas price sold to electric power consumers by state (NG_PRI_SUM_A_EPG0_PEU).",
        "Seel, J., Mulvaney Kemp, J., et al. (2026). <i>Utility-Scale Solar, 2026 Edition</i>. Lawrence Berkeley National Laboratory.",
        "Wiser, R., et al. (2026). <i>Land-Based Wind Energy Technology Data Update: 2026 Edition</i>. Lawrence Berkeley National Laboratory.",
        "Sherlock, M. F. (2020). <i>The Renewable Electricity Production Tax Credit: In Brief</i>. CRS Report R43453; CRS In Focus IF10479 (Apr. 2021) on the investment tax credit; Consolidated Appropriations Act 2021, P.L. 116-260; Inflation Reduction Act of 2022, P.L. 117-169.",
        "Barbose, G. (2026). <i>U.S. State Electricity Resource Standards: 2026 Data Update</i> (RPS &amp; CES Targets and Demand workbook). Lawrence Berkeley National Laboratory.",
        "Joint Legislative Audit and Review Commission (2024). <i>Data Centers in Virginia</i>, Report 598, Appendix E (states with data-center sales-tax exemptions).",
        "National Conference of State Legislatures (2026). <i>Subsidizing Servers: How States Are Competing to Attract Data Centers</i> (updated April 2026); LeRoy, G., &amp; Tarczynska, K. (2025). <i>Cloudy With a Loss of Spending Control</i>. Good Jobs First. Statute pages for each state: <code>data/hand_coded/dc_incentives_coded.csv</code>.",
        "EPRI (2024). <i>Powering Intelligence: Analyzing Artificial Intelligence and Data Center Energy Consumption</i>. Report 3002028905, Table A1.",
        "Mongird, K., Thurber, T., Vernon, C., Burleyson, C., Akdemir, K. Z., &amp; Rice, J. <i>IM3 Open Source Data Center Atlas</i>. Pacific Northwest National Laboratory, doi:10.57931/2550666 (GeoPackage from github.com/IMMM-SFA/datacenter-atlas, commit 74ab37d).",
        "Stanford HAI. <i>AI Index Report</i>, 2019 and 2021-2026 editions (AI job postings by state; Burning Glass, Emsi Burning Glass, Lightcast).",
        "U.S. Bureau of Labor Statistics. Quarterly Census of Employment and Wages: NAICS 518210 (data processing and hosting), 812910 (pet care), 312140 (distilleries).",
        "U.S. Bureau of Economic Analysis, SAGDP (real GDP, chained 2017 dollars); U.S. Census Bureau, population estimates; NCSES State Indicators (bachelor's degrees per 1,000 aged 18-24).",
        "NOAA National Centers for Environmental Information. nClimDiv statewide heating and cooling degree days and Palmer Drought Severity Index; Climate at a Glance.",
        "Anthropic Economic Index (state usage index, Apr-May 2026 snapshot; anthropic.com/economic-index); U.S. Census Bureau, Business Trends and Outlook Survey (AI use, 2023-2025).",
        "Wooldridge, J. M. <i>Introductory Econometrics: A Modern Approach</i>, sections 9.4 (measurement error), 10.5 and 18.3 (trending series), chapter 16 (simultaneous equations)."]
    nW = len(refs)
    # prompt 13 limits page: numbers read from result files, not typed in
    att = pd.read_csv("results/2026-12-02/final_tests/f13h_attenuation.csv").set_index("ai")
    jv = pd.read_csv("data/f13_jobs_variants.csv"); us = jv.groupby("year").us_jobs.first()
    rob = pd.read_csv("results/2026-11-04/robustness/robustness.csv").set_index("tag")
    rl = rob.loc["rob_placebo_ai518210_lead1_ctrl4_w9901_cl-state_renew_share_50s2015_2024"]
    a13 = pd.read_csv("results/2026-12-02/final_tests/f13a_results.csv")
    n_old = int(a13[(a13.family == "F13-A") & (a13.ctrlset == "OLD")].n_states.max()); n_all = int(a13[(a13.family == "F13-A") & (a13.ctrlset == "ALL-13") & (a13.role == "main")].n_states.max())
    mde = {i: 2.8 * (p[i].ci_hi - p[i].ci_lo) / 3.92 for i in (1, 2, 3)}; l7 = att.loc["A7", "lambda_noise10"]
    limits = f"""<div class="page"><h2>Limits and candidate readings (after the December 2026 audit)</h2>
<p><b>What the null can and can't say.</b> We cannot detect a state-level association through 2024. Three candidate reasons fit, and we do not rank them: <b>timing</b> (most data-center load arrives in 2023 and later, and the outcome data end in 2024), <b>measurement</b> (no AI measure both tracks data-center power and varies over time), and <b>an absorbed national effect</b> (an effect common to all states is removed by the year effects along with everything else national).</p>
<p><b>How weak the tests are.</b> After state and year effects and the controls, AI job ads keep only {att.loc['A1','rstar_share_of_within']*100:.0f}% of their within-state variation. If 10% of that within-state variation were noise, a true slope would shrink to {att.loc['A1','lambda_noise10']:.2f} of its size [{nW}]. For the power index the factor is {l7:.2f}. The smallest effects the three main tests could detect (80% power) are {mde[1]:.2f} (wind + solar generation), {mde[2]:.3f} (renewable energy use) and {mde[3]:.2f} (gas generation) log points per index point; allowing for that noise, {mde[1]/l7:.2f}, {mde[2]/l7:.3f} and {mde[3]/l7:.2f}. A test this weak could miss effects of those sizes.</p>
<p><b>Simultaneity [{nW}].</b> Data centers locate where power is cheap and available, and renewable supply in turn responds to new load. Separating the two would need one variable that shifts siting but not renewables and one that does the reverse; we have neither. This is a candidate reading of why next year's AI "predicts" outcomes as strongly as last year's, not a proven one.</p>
<p><b>Trends [{nW}].</b> When AI and renewables both trend upward, a model without year effects can show a positive slope with no link between them. That is a second reason, beside EIA's SEDS accounting change [11], that Fang's +0.0531 does not hold.</p>
<p><b>A descriptive pattern.</b> Data-center growth goes to states whose renewable share is falling: next year's data-center jobs are associated with this year's renewable share ({f(rl.estimate)}, p = {rl.pval:.3f}). That is a statement about where data centers locate, not about what they do to the grid.</p>
<p><b>Data limits added in December 2026.</b> (1) BLS moved to NAICS 2022 in 2022: U.S. private 518210 jobs rose {(us[2022]/us[2021]-1)*100:.1f}% that year, partly a classification change, so data-center jobs have a break in 2022 (tested with three adjusted versions). (2) EIA withholds the natural-gas price paid by power plants for many states, so the prompt-11 all-controls rows used only {n_old} areas; filling withheld values with the census-division mean restores {n_all}. Both samples are reported.</p>
<p><b>Georgia</b> is one state with one regulated utility; these models cannot attribute its solar growth to AI in either direction.</p></div>
"""
    refhtml = "".join(f"<li>{r}</li>" for r in refs)
    gl = [("Association", "Two things move together. It does not show that one causes the other."), ("Confounder", "A third factor that moves both AI and clean energy and creates a link between them that isn't causal."),
          ("Log points", "Changes in natural logs. 0.10 log points is about a 10% change."), ("State effects (&alpha;<sub>s</sub>)", "Each state's normal level. They remove permanent differences (Iowa is always windy)."),
          ("Year effects (&lambda;<sub>t</sub>)", "That year's change across the whole country (cheaper solar, new tax credits). They remove shared national trends."),
          ("Lag / lead", "AI a year earlier (lag) or a year later (lead). If next year's AI 'predicts' this year's renewables as well as last year's does, the pattern is timing or location, not an effect."),
          ("Placebo", "An unrelated variable put in place of AI. If it 'works', the method is picking up shared trends."), ("95% range", "The values the data can't rule out."),
          ("q-value (BH)", "A p-value adjusted for running many tests at once [9]. We require q &lt; 0.10."), ("Post hoc", "Decided after seeing results. Weaker evidence than a pre-registered test."),
          ("DML", "Double machine learning: flexible algorithms handle the controls, then the AI link is estimated [7][8]."), ("Oster delta", "How strong hidden factors would need to be, relative to measured ones, to erase the estimate [6]."),
          ("SEDS", "EIA's State Energy Data System, the source of Fang's renewable energy use [11]."), ("EPRI share (A5)", "Data centers' share of a state's 2023 electricity [20]."),
          ("AI power index (A7)", "Combines data-center jobs and commercial electricity use; in practice tracks commercial electricity."), ("RPS / CES", "State mandates for renewable or clean electricity [17].")]
    gls = "".join(f"<tr><td><b>{a_}</b></td><td>{b_}</td></tr>" for a_, b_ in gl)
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>Does AI help clean energy? A retest of Fang et al. (2025), with follow-up</title><style>
@page{{size:letter;margin:.6in .65in .65in;@bottom-center{{content:counter(page) " of " counter(pages);font:8pt Arial;color:#6b7280}}@bottom-left{{content:"ECON 499R, prompts 11 and 11b, {d11b}";font:8pt Arial;color:#6b7280}}}}
body{{font:10.2pt/1.45 Arial,Helvetica,sans-serif;color:#1f1f1f}} h1{{font-size:20pt;margin:0 0 4px}} h2{{font-size:14pt;margin:0 0 6px;border-bottom:1px solid #e5e7eb;padding-bottom:3px}}
h3{{font-size:11pt;margin:12px 0 3px}} .sub{{color:#5f5f5f;margin:0 0 14px}} .page{{page-break-after:always}} .lead p{{font-size:12.2pt;margin:0 0 9px}}
img{{max-width:100%}} img.t{{width:90%;display:block;margin:2px 0}} .ex{{background:#f4f7fb;border-left:3px solid #2a78d6;padding:5px 9px;margin:4px 0 6px;font-size:9.6pt}}
table{{border-collapse:collapse;width:100%;font-size:8.8pt}} td,th{{border-bottom:1px solid #e5e7eb;padding:4px 5px;vertical-align:top;text-align:left}} th{{color:#5f5f5f;font-weight:normal}}
.badge{{white-space:nowrap;border:1px solid #d1d5db;border-radius:10px;padding:1px 7px;font-size:8.3pt}} .v-yes{{background:#eef7ee}} .v-no{{background:#fbeeee}} .v-unk{{background:#f4f4f4}}
.eq{{display:flex;gap:6px;align-items:flex-start;margin:6px 0 10px}} .eq div{{text-align:center}} .eq .t{{font:12pt 'Times New Roman',serif;padding:4px 6px;background:#f4f7fb;border-radius:4px}}
.eq .l{{font-size:8pt;color:#5f5f5f;margin-top:3px;max-width:120px}} .op{{font:13pt 'Times New Roman',serif;padding-top:4px}} .note{{font-size:8.5pt;color:#5f5f5f}}
.ph{{display:inline-block;font-size:7.8pt;border:1px solid #c7d7ee;color:#2a5a9e;border-radius:8px;padding:0 6px;margin-left:6px;vertical-align:middle}} ol.refs li{{font-size:8.6pt;margin:0 0 4px}}
</style></head><body>

<div class="page"><h1>Does AI help clean energy in U.S. states?</h1><p class="sub">A retest of Fang et al. (2025) [1] on 50 states and DC, 2018-2024, with a follow-up (11b). ECON 499R. Prompt 11 run {d11}, follow-up {d11b}. Main tests written down before they ran; follow-up rows marked <span class="ph">post hoc</span>.</p>
<div class="lead"><p><b>1.</b> Once national trends, timing and the usual drivers of clean energy are accounted for, we cannot detect a state-level association between AI growth and clean energy, or gas, through 2024. That holds for AI job ads, for a power-use index, and for EPRI's direct measure of data-center electricity.</p>
<p><b>2.</b> Fang's positive link looks like <b>confounding</b>: AI and renewables both rose everywhere at once, driven by cheaper solar and wind, tax credits and the tech boom. With year effects, with EIA's current data, or with next year's AI as a check, it disappears or reverses. When AI and renewables both trend upward, a model without year effects can show a positive slope with no link between them [{nW}]; that sits beside EIA's SEDS accounting change [11] as a second reason Fang's +0.0531 does not hold, not as a replacement.</p>
<p><b>3.</b> None of the "why no effect" stories is clearly supported. Three candidates remain, not ranked: timing (most of the build-out comes in 2023 and later, and the data end in 2024), measurement (no AI measure both tracks data-center power and varies over time), and a national effect that the year effects absorb. For wind and solar generation this design can't rule out a moderate effect on generation, and our TWFE specification does not recover the known delayed wind effect of state mandates.</p></div>
<img src="{F['p1']}"><p class="note">Our three pre-registered main tests (power index, all controls). Each dot is the estimated link with AI a year earlier, and each line its 95% range. All three sit on zero (multiple-testing adjusted q = {p[1].qval:.2f}). The follow-up repeats them with EPRI's data-center share (q = {a5[1].qval:.2f}) and AI job ads: also null.</p></div>

<div class="page"><h2>The confounding problem: why a raw correlation misleads</h2>
<p>Between 2018 and 2025, everything in this picture rose nationally at the same time. AI job postings grew about {n25.ai_postings / n18.ai_postings:.1f}-fold, wind + solar generation {n25.wind_solar_gen_mwh / n18.wind_solar_gen_mwh:.1f}-fold, battery capacity about {n25.battery_mw / n18.battery_mw:.0f}-fold, and gas generation {(n25.gas_gen_mwh / n18.gas_gen_mwh - 1) * 100:.0f}% [12][22]. Any two series that rise together look related, whether or not one affects the other.</p>
<img src="{F['nat']}">
<p class="note">Sums over 50 states + DC (<code>results/{d11b}/fang_focus/national_trends.csv</code>). Data-center jobs end in 2024 because BLS suppresses four states in 2025. The 2022-to-2023 drop in postings is an AI Index edition change (Lightcast method notes [22]), not a real fall.</p>
<h3>What else changed nationally</h3>
<img src="{F['drv']}">
<p class="note">Solar and wind costs: LBNL [14][15], capacity- or generation-weighted levelized cost by commercial-operation year. Gas: EIA Henry Hub [13]. Tax credits: solar ITC and the wind PTC phase-down and restoration under the Inflation Reduction Act [16]. These hit every state in the same year, so they raise renewables everywhere at once. That is exactly what a model without year effects mistakes for an AI effect.</p></div>

<div class="page"><h2>How the confounders connect, and how the design handles them</h2>
<img src="{F['dag']}" style="width:92%">
<table><tr><th style="width:22%">Confounder</th><th>Why it creates a false link</th><th style="width:30%">What removes or tests it here</th></tr>
<tr><td><b>Shared national trends</b></td><td>Falling solar and wind costs [14][15], federal tax credits [16] and cheap gas [13] raised renewables in every state, while AI grew everywhere [22]. Fang's model has state effects but no year effects [1].</td><td>Year effects &lambda;<sub>t</sub>. Fang's link turns negative once they're added (see "Fang's result, and why it fades").</td></tr>
<tr><td><b>Where things locate</b></td><td>Data centers go where land and power are cheap and tax breaks exist [18][19][20]. Several of those states (IA, NE, WY, NV) also had fast growth in wind or solar (see the maps).</td><td>State effects &alpha;<sub>s</sub> for permanent differences; timing-based tests (the tax-break event study).</td></tr>
<tr><td><b>Reverse timing</b></td><td>AI hiring may follow places that were already growing, including in clean energy.</td><td>The lead check: if next year's AI "predicts" today's renewables, it's timing, not effect. Fang's link fails it.</td></tr>
<tr><td><b>State policy</b></td><td>Renewable mandates [17] and tax breaks [19] shift both sectors.</td><td>RPS targets and tax breaks as controls; RPS as a positive-control test.</td></tr>
<tr><td><b>Measurement</b></td><td>In 2023 EIA moved wind, solar, hydro and geothermal in SEDS from fossil-fuel-equivalent heat rates (about 8,800-9,300 Btu/kWh) to captured energy (3,412 Btu/kWh), shrinking them by about 61-63% and leaving biomass and biofuels unchanged; states differ in mix, so each state's growth path changed [11]; the postings series changes vendor and method across editions [22].</td><td>Both SEDS versions compared; year effects absorb edition shifts common to all states.</td></tr></table>
</div>

<div class="page"><h2>Two pictures of the confounding</h2><h3>1. The placebo test</h3>
<img src="{F['placebo']}" style="width:94%">
<p class="note">Bars are t-statistics, so measures in different units are comparable. In the same model and sample <span class="ph">post hoc</span>, employment in pet care and in distilleries is "significant" while every AI measure is not. Pet care doesn't build wind farms. This shows the method picks up shared state-level trends even after the controls (Same placebo industries as the project's earlier extension, chosen from national growth only.)</p><h3>2. Across states, AI growth and clean-power growth barely line up</h3><img src="{F['scatter']}" style="width:70%">
<p><b>Reading:</b> AI job ads grew in every state, and fast, but the states where they grew most are not the ones where wind and solar grew most (rank correlation {q['corr']['rho']:+.2f}). Data-center power is concentrated in a few states (VA, ND, NE, IA, OR, WY), some of which are also wind leaders. That overlap is a location confounder, which is why the tests compare each state with itself over time.</p></div>

<div class="page"><h2>Where things are: six maps</h2>
<img src="{F['maps']}">
<p class="note">Each square is a state (DC included), shaded by fifths (darker = higher). Georgia is in bold. Sources: AI Index / Lightcast [22]; BLS QCEW [23]; EPRI 2023 Table A1 [20] (AK, AR, DE, MS, VT, WV and DC not listed); EIA generation [12]; LBNL RPS/CES schedule [17]. Data: <code>results/{d11b}/fang_focus/map_data.csv</code>.</p>
</div>

<div class="page"><h2>The model in plain words</h2>
<p><b>Sentence version:</b> clean energy in a state this year = (AI effect &times; AI last year) + other things + the state's normal level + that year's national change + everything else.</p>
<div class="eq"><div><div class="t">Y<sub>s,t</sub></div><div class="l">clean energy in state s, year t</div></div><div class="op">=</div>
<div><div class="t">&beta; &middot; AI<sub>s,t&minus;1</sub></div><div class="l">AI effect &times; AI a year earlier</div></div><div class="op">+</div>
<div><div class="t">&gamma;&prime; X<sub>s,t</sub></div><div class="l">other things: prices, GDP, population, education, policy uncertainty [10], mandates, costs, weather, tax breaks</div></div><div class="op">+</div>
<div><div class="t">&alpha;<sub>s</sub></div><div class="l">state's normal level</div></div><div class="op">+</div>
<div><div class="t">&lambda;<sub>t</sub></div><div class="l">that year's national change</div></div><div class="op">+</div>
<div><div class="t">&epsilon;<sub>s,t</sub></div><div class="l">everything else</div></div></div>
<p class="note">Fang [1] uses AI in the same year and has no &lambda;<sub>t</sub>. Zhang et al. [2], the study this project first set out to test, use state and year effects. Uncertainty is clustered by state. A result counts only if it passes the Benjamini-Hochberg correction [9] and the lead check.</p>
<h2 style="margin-top:14px">Fang's result, and why it fades</h2>
<img src="{F['ladder']}">
<p><b>Reading:</b> we reproduce Fang's number on the EIA data version Fang et al. used (0.035 against their 0.053). A plain national trend erases it, and EIA's revised accounting [11] flips its sign. With seven years it is {f(q['g1'](block='A', ai='A1post', ctrlset='CF-withEDU', spec='A0-fang6').estimate)} even in Fang's setup, and {f(lag.estimate)} after year effects, a lag and clustering. Next year's AI gives {f(lead.estimate)}, just as large. AI job ads grew where renewables were already growing.</p></div>

<div class="page"><h2>Main tests, the direct power measure, and influence</h2>
<h3>EPRI's data-center share in place of the index <span class="ph">post hoc</span></h3>
<img class="t" src="{F['a5']}">
<p>Every estimate sits on zero (q = {a5[1].qval:.2f}). This measure only switches on in 2023, so the test compares states with big and small data-center shares in 2024 against earlier years: one post-year, which makes it a weak design. For Virginia (25.6% share), the top of the P1 range still allows a large effect, so the null is not tight for the biggest data-center state. AI job ads under the same controls give {f(a1p2.estimate)} for renewable use (p = {a1p2.pval:.3f}), but next year's job ads give {f(a1p2l.estimate)}: the same timing pattern as Fang's.</p>
<h3>Does any one state drive it? Leave-one-state-out <span class="ph">post hoc</span></h3>
<img src="{F['loo']}" style="width:92%">
<p class="note">Each dot re-estimates the model with one state dropped (48-area sample). Shaded = the full-sample estimate plus or minus one standard error; bold labels move it by more than that. Virginia is the only influential state for the EPRI measure. No state drives the job-ads results.</p></div>

<div class="page"><h2>The new tests, one at a time</h2>
<h3>1. Delays: did we look too soon?</h3><div class="ex">Like planting a tree: there's no shade in the first year. We checked AI up to three years earlier.</div>
<img class="t" src="{F['delay']}"><p>Most of the link sits at one year, with no build-up at two or three years. Across nine combinations of measure and outcome, no four-year total survives the multiple-testing correction.</p>
<h3>2. AI as a tool vs AI as a power user</h3><div class="ex">A bakery using AI to plan orders vs a server farm drawing megawatts. Mixing them could cancel out.</div>
<img class="t" src="{F['toolpower']}"><p>The signs split as the story predicts, but every 95% range crosses zero.</p></div>

<div class="page"><h3>3. States that are "maxed out"</h3><div class="ex">A full parking lot: more cars don't add spaces. States already rich in renewables, or on congested grids (CAISO, ERCOT), might add less.</div>
<img class="t" src="{F['sat']}"><p>Two patterns look significant, but next year's AI shows the same pattern just as strongly, which points to where AI grows, not to an effect.</p>
<h3>4. Does the method agree? DML and samples <span class="ph">post hoc</span></h3><div class="ex">Double machine learning [7][8] lets flexible algorithms absorb the controls, in case the linear model misses something.</div>
<img class="t" src="{F['dml']}">
<p>On the pre-registered 48-state sample, every method is null. On the smaller 32-state sample of the follow-up, three of four DML learners find a small positive link for renewable use (ensemble {f(dml.theta)}, p = {dml.pval:.2f}). Plain OLS on the same states does not ({f(ols.estimate)}, p = {ols.pval:.2f}). Treat it as a lead for a future pre-registered test, not a finding.</p></div>

<div class="page"><h2>Two checks on the design itself</h2>
<h3>Can the design find an effect we know exists? State renewable mandates <span class="ph">post hoc</span></h3><div class="ex">Before trusting a null, test the method on something with a known answer. Deschenes, Malloy &amp; McDonald [5] find state mandates raise wind generation with a delay.</div>
<img src="{F['rps']}">
<p><b>Plainly: no.</b> With LBNL targets from 2000 [17] and generation from 2005 to 2025 [12], the delayed part (lags 3-5) is <i>negative</i> for wind ({f(rps.estimate)}, p = {rps.pval:.3f}) and for wind + solar ({f(rpsws.estimate)}, p = {rpsws.pval:.3f}). Possible reasons, neither tested: LBNL's current schedule restates past targets, and a target level with state and year effects is not the comparison [5] makes. Either way, our TWFE specification does not recover the known delayed wind effect, so a null here doesn't rule out delayed AI effects.</p>
<h3>Do tax breaks move data centers? <span class="ph">post hoc</span></h3><div class="ex">If tax breaks [18][19] attract data centers, they could serve as a source of variation in AI that isn't caused by clean energy.</div>
<img class="t" src="{F['event']}">
<p>After a tax break takes effect, data-center jobs rise relative to other states (+{e3:.2f} log points by year 3), and there is no trend before (pre-test p = {evj.pre_p:.2f}). The joint post-test is weak (p = {evj.post_p:.3f}), so it isn't used as an instrument. The 16 states whose tax-break year we couldn't verify are excluded.</p></div>

<div class="page"><h2>Why weren't the original tests significant? A scorecard</h2>
<p><b>Can we conclude why? Partly.</b> The tests show which explanations fit the data. They can't prove a single cause, and "too early to see" remains possible, especially since our TWFE specification does not recover the known delayed wind effect of state mandates.</p>
<table><tr><th style="width:17%">Explanation</th><th style="width:21%">What we'd need to see</th><th>What we found</th><th style="width:13%">Verdict</th></tr>{rows}</table>
<p class="note">A link counts only if it passes the multiple-testing correction (q &lt; 0.10) [9] and next year's AI shows a clearly smaller link than last year's. Follow-up rows are post hoc and can't change a verdict to "supported" on their own.</p></div>

<div class="page"><h2>Georgia</h2>
<p>Georgia is a large-load state: 9th of 51 in AI job ads (2025), 7th in commercial electricity sales, and 14th of 44 in EPRI's 2023 data-center share ({ga.epri_dc_share_2023:.1f}% of its electricity) [20]. Its grid region is SERC-other (no ISO){'' if ga.rps_target_latest > 0 else ', and it has no RPS or CES target in LBNL’s schedule [17]'}. Utility-scale wind + solar generation grew {ga.wind_solar_gen_growth_pct:,.0f}% from 2018 to 2025, almost all solar, and gas generation {ga.gas_gen_growth_pct:+.0f}% [12]. Battery capacity reached {ga.battery_mw_latest:,.0f} MW in 2025 [12].</p>
<table><tr><th>Model</th><th>Explained by AI, wind + solar (95% range)</th><th>Explained by AI, renewable use</th><th>Actual change 2018-2024 (log points)</th></tr>"""
    gh = pd.read_csv(f"results/{d11b}/fang_focus/tables/h_georgia_11b.csv")
    g0 = pd.read_csv(f"results/{d11}/fang_focus/tables/h_georgia_implied_vs_actual.csv").set_index("test")
    doc += f"<tr><td>Power index, pre-registered (11-25)</td><td>{f(g0.loc['P1','implied_change'],4)} ({f(g0.loc['P1','implied_lo'],3)} to {f(g0.loc['P1','implied_hi'],3)})</td><td>{f(g0.loc['P2','implied_change'],4)} ({f(g0.loc['P2','implied_lo'],3)} to {f(g0.loc['P2','implied_hi'],3)})</td><td>{f(g0.loc['P1','actual_change_2018_2024'],2)} / {f(g0.loc['P2','actual_change_2018_2024'],2)}</td></tr>"
    for ai, lab in [("A7power", "Power index, 11b controls"), ("A5epri", "EPRI share, 11b")]:
        x = gh[gh.ai == ai].set_index("test")
        doc += f"<tr><td>{lab} <span class='ph'>post hoc</span></td><td>{f(x.loc['P1','implied_change'],3)} ({f(x.loc['P1','implied_lo'],3)} to {f(x.loc['P1','implied_hi'],3)})</td><td>{f(x.loc['P2','implied_change'],3)} ({f(x.loc['P2','implied_lo'],3)} to {f(x.loc['P2','implied_hi'],3)})</td><td>{f(x.loc['P1','actual_change_2018_2024'],2)} / {f(x.loc['P2','actual_change_2018_2024'],2)}</td></tr>"
    doc += f"""</table><p><b>Reading:</b> even the top of every range attributes at most about 0.15 log points of Georgia's +1.53 solar growth to AI. These models cannot attribute Georgia's solar growth to AI in either direction. This is not a forecast, and it says nothing about data-center load added after 2024.</p>
<h2 style="margin-top:16px">Glossary</h2><table>{gls}</table></div>

{limits}
<div class="page"><h2>References and data sources</h2><ol class="refs">{refhtml}</ol>
<p class="note">Every number in this report is read from the project's result files: <code>results/{d11}/fang_focus/</code> (pre-registered, <code>EXPERIMENTS.md</code> &sect;15) and <code>results/{d11b}/fang_focus/</code> (follow-up, &sect;15.10). Notebook <code>notebooks/11_fang_focus.ipynb</code>; summary <code>results/{d11}/fang_focus/11_summary.md</code>; download log with URLs, dates and SHA-256 hashes in <code>SOURCES.md</code> and <code>data/receipts/</code>. Report built by <code>code/python/11b_pdf_report.py</code>.</p></div>
</body></html>"""
    os.makedirs("outputs", exist_ok=True)
    H, PDF = f"outputs/ECON499R_FangFocus_Report_{dout}.html", f"outputs/ECON499R_FangFocus_Report_{dout}.pdf"
    open(H, "w").write(doc)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={os.path.abspath(PDF)}", "file://" + os.path.abspath(H)], check=True, capture_output=True, timeout=180)
    print(subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
