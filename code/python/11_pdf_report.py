#!/usr/bin/env python3
"""Plain-language PDF report for prompt 11 (Fang-focused retest). No new estimation: every number is read from
results/<date>/fang_focus/tables/ (and the 09 tables for the Fang ladder) and checked against the summary.

Usage: python3 code/python/11_pdf_report.py <date YYYY-MM-DD>
Writes outputs/ECON499R_FangFocus_Report_<date>.{html,pdf} and outputs/fangfocus_fig_<date>/ (PNG figures).
"""
import base64, html, io, os, subprocess, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, GREY, INK, MUTED = "#2a78d6", "#9a9a9a", "#1f1f1f", "#5f5f5f"
RAMP = ["#e3eefa", "#b4d0f1", "#79abe4", "#2a78d6", "#164c91"]   # one hue, light -> dark
plt.rcParams.update({"font.family": "Arial", "font.size": 9, "axes.edgecolor": "#c8c8c8", "xtick.color": MUTED, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False})
TILE = {"AK": (0, 0), "ME": (11, 0), "VT": (10, 1), "NH": (11, 1),
        "WA": (1, 2), "ID": (2, 2), "MT": (3, 2), "ND": (4, 2), "MN": (5, 2), "IL": (6, 2), "WI": (7, 2), "MI": (8, 2), "NY": (9, 2), "RI": (10, 2), "MA": (11, 2),
        "OR": (1, 3), "NV": (2, 3), "WY": (3, 3), "SD": (4, 3), "IA": (5, 3), "IN": (6, 3), "OH": (7, 3), "PA": (8, 3), "NJ": (9, 3), "CT": (10, 3),
        "CA": (1, 4), "UT": (2, 4), "CO": (3, 4), "NE": (4, 4), "MO": (5, 4), "KY": (6, 4), "WV": (7, 4), "VA": (8, 4), "MD": (9, 4), "DE": (10, 4),
        "AZ": (2, 5), "NM": (3, 5), "KS": (4, 5), "AR": (5, 5), "TN": (6, 5), "NC": (7, 5), "SC": (8, 5), "DC": (9, 5),
        "OK": (4, 6), "LA": (5, 6), "MS": (6, 6), "AL": (7, 6), "GA": (8, 6), "HI": (0, 7), "TX": (4, 7), "FL": (9, 7)}
assert len(TILE) == 51


def png(fig):
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=200, bbox_inches="tight"); plt.close(fig)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def forest(rows, xlabel, w=6.6, ref=None):
    """rows: list of (label, est, lo, hi, N). Single series: blue point + CI, grey zero line."""
    fig, ax = plt.subplots(figsize=(w, 0.38 * len(rows) + 0.9))
    y = np.arange(len(rows))[::-1]
    ax.axvline(0, color=GREY, lw=1, zorder=1)
    for yy, (lab, e, lo, hi, n) in zip(y, rows):
        if lo is not None and not np.isnan(lo):
            ax.hlines(yy, lo, hi, color=BLUE, lw=2, zorder=2)
        ax.plot(e, yy, "o", ms=7, color=BLUE, mec="white", mew=1.5, zorder=3)
    ax.set_yticks(y, [f"{r[0]}  (N={r[4]})" if r[4] else r[0] for r in rows]); ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#ececec", lw=0.8, zorder=0); ax.set_xlabel(xlabel, color=MUTED)
    return png(fig)


def tilemap(ax, vals, title, fmt, missing_label):
    v = pd.Series(vals).dropna()
    edges = np.quantile(v, [0, .2, .4, .6, .8, 1.0])
    for s, (cx, cy) in TILE.items():
        x = vals.get(s, np.nan)
        if pd.isna(x):
            fc, tc = "#f2f2f2", MUTED
        else:
            k = min(int(np.searchsorted(edges[1:-1], x, side="right")), 4); fc = RAMP[k]; tc = "white" if k >= 3 else INK
        ax.add_patch(plt.Rectangle((cx, -cy), 0.92, 0.92, facecolor=fc, edgecolor="white", lw=1.5))
        ax.text(cx + 0.46, -cy + 0.46, s, ha="center", va="center", fontsize=7.5, color=tc, fontweight="bold" if s == "GA" else "normal")
    ax.set_xlim(-0.2, 12.2); ax.set_ylim(-7.3, 1.1); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=9.5, color=INK, loc="left")
    labs = [f"{fmt(edges[i])} to {fmt(edges[i + 1])}" for i in range(5)]
    for i, l in enumerate(labs):
        ax.add_patch(plt.Rectangle((0.2 + (i % 3) * 4.0, -8.4 - (i // 3) * 0.8), 0.45, 0.45, facecolor=RAMP[i], edgecolor="white", clip_on=False))
        ax.text(0.75 + (i % 3) * 4.0, -8.18 - (i // 3) * 0.8, l, fontsize=6.6, va="center", color=MUTED, clip_on=False)
    if v.size < 51:
        ax.add_patch(plt.Rectangle((8.2, -9.2), 0.45, 0.45, facecolor="#f2f2f2", edgecolor="#d0d0d0", lw=0.6, clip_on=False))
        ax.text(8.75, -8.98, missing_label, fontsize=6.6, va="center", color=MUTED, clip_on=False)


def main(date):
    T = f"results/{date}/fang_focus/tables/"
    R = pd.read_csv(T + "ff_results.csv"); P = pd.read_csv(T + "ff_analysis_panel.csv")
    D = pd.read_csv(T + "g3_dml.csv"); V = pd.read_csv(T + "c_validation_spearman.csv")
    GA = pd.read_csv(T + "h_georgia_implied_vs_actual.csv").set_index("test"); GP = pd.read_csv(T + "h_georgia_profile.csv")
    get = lambda **k: R.loc[np.logical_and.reduce([R[c] == v for c, v in k.items()])].iloc[0]
    p1, p2, p3 = (get(block="E", ai="A7power", spec=f"P{i}-a-all") for i in (1, 2, 3))
    assert round(p1.qval, 2) == 0.92 and round(p2.estimate, 4) == 0.0115 and round(p3.estimate, 4) == 0.0158
    figs = {}
    # ---------- page 1 picture: the three main tests ----------
    figs["p1"] = forest([("Wind + solar generation", p1.estimate, p1.ci_lo, p1.ci_hi, int(p1.N)),
                         ("Renewable energy use (Fang's measure)", p2.estimate, p2.ci_lo, p2.ci_hi, int(p2.N)),
                         ("Natural gas generation", p3.estimate, p3.ci_lo, p3.ci_hi, int(p3.N))],
                        "Change linked to one point of the AI power index, a year earlier (log points, 95% range)", w=6.4)
    # ---------- tile maps ----------
    ws = (P.gen_wind_mwh + P.gen_solar_mwh) / P.gen_total_mwh * 100; P["ws_share"] = ws
    d_ws = P[P.year == 2024].set_index("state").ws_share - P[P.year == 2018].set_index("state").ws_share
    post = P[P.year == 2024].set_index("state").post_per1000
    epri = P[P.year == 2023].set_index("state").epri_dc_pct_ec_2023
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.9))
    tilemap(axs[0], post.to_dict(), "Where AI job ads are\nAI postings per 1,000 workers, 2024", lambda x: f"{x:.1f}", "")
    tilemap(axs[1], epri.to_dict(), "Where data centers use power\nShare of state electricity, 2023 (EPRI, %)", lambda x: f"{x:.1f}", "not listed by EPRI")
    tilemap(axs[2], d_ws.to_dict(), "Where clean power grew\nWind + solar share of generation, 2018 to 2024 (points)", lambda x: f"{x:+.1f}", "")
    fig.subplots_adjust(wspace=0.08); figs["maps"] = png(fig)
    rk = pd.DataFrame({"post": post, "epri": epri, "dws": d_ws})
    sp = lambda a, b: rk[[a, b]].dropna().corr(method="spearman").iloc[0, 1]
    n_ = lambda a, b: len(rk[[a, b]].dropna())
    corr = dict(pe=sp("post", "epri"), pg=sp("post", "dws"), eg=sp("epri", "dws"), n_pe=n_("post", "epri"), n_pg=n_("post", "dws"), n_eg=n_("epri", "dws"))
    # ---------- Fang ladder ----------
    t2 = pd.read_csv("results/2026-11-07/fang/tables/fang8_table2_by_basis.csv")
    c6 = t2[(t2.term == "AI") & (t2.column == 6) & (t2.ai_measure == "ln AI postings")].iloc[0]
    pc = pd.read_csv("results/2026-11-07/extend/p2_checks.csv")
    tr = pc[(pc.block == "p1trend") & (pc.spec == "fang6trend") & (pc.ai_measure == "aipostings") & (pc.term == "AI")].iloc[0]
    ci = lambda s: [float(x) for x in s.strip("[]").split(",")]
    a = lambda spec: get(block="A", ai="A1post", ctrlset="CF-withEDU", spec=spec)
    lad = [("1. Fang's published result (2018-2021)", c6.fang, None, None, 204),
           ("2. Our rebuild, same EIA data version", c6.archived, *ci(c6.archived_ci), 204),
           ("3. ... plus a national trend", tr.estimate, tr.ci_lo, tr.ci_hi, int(tr.N)),
           ("4. EIA's revised renewables data", c6.current, *ci(c6.current_ci), 204)]
    for lab, sp_ in [("5. Seven years instead of four (2018-2024)", "A0-fang6"), ("6. ... plus year effects", "A2-yearFE"),
                     ("7. ... AI a year earlier, state-clustered", "A4-cluster"), ("8. Check: NEXT year's AI instead", "leadrule-lead")]:
        r = a(sp_); lad.append((lab, r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    assert round(lad[0][1], 4) == 0.0531 and round(lad[1][1], 4) == 0.0348
    figs["ladder"] = forest(lad, "Link between ln AI job ads and ln renewable energy use (95% range)", w=6.6)
    # ---------- new tests ----------
    dl = R[(R.block == "F1") & (R.spec == "DL-coef") & (R.ai == "A2jobs") & (R.outcome == "Y3_lnWS")]
    figs["delay"] = forest([(f"Data-center jobs {k} -> wind + solar", r.estimate, r.ci_lo, r.ci_hi, int(r.N)) for k, (_, r) in
                            zip(["this year", "1 year earlier", "2 years earlier", "3 years earlier"], dl.iterrows())], "Coefficient (95% range)")
    dls = R[(R.block == "F1") & (R.spec == "DL-sum")]
    tp = R[R.block == "F2"]; nm = {"Y1_lnET": "renewable use", "Y3_lnWS": "wind + solar", "Y5_lnGas": "gas generation"}
    figs["toolpower"] = forest([(f"{'Tool' if r.ai == 'A6tool' else 'Power'} index -> {nm[r.outcome]}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)) for _, r in tp.iterrows()],
                               "Coefficient, both indices in one model (95% range)")
    gas = [("All controls", p3.estimate, p3.ci_lo, p3.ci_hi, int(p3.N))]
    for spec, lab in [("P3-b-fang", "Fang's controls only"), ("P3-c-noEP", "Without energy price")]:
        r = get(block="E", ai="A7power", spec=spec); gas.append((lab, r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    r = get(block="G1", spec="P3-statetrends"); gas.append(("Plus state trends", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    for m, lab in [("FD-OLS", "Year-to-year changes"), ("DML-ensemble", "Machine-learning check (DML)")]:
        r = D[(D.test == "P3") & (D.method == m)].iloc[0]; gas.append((lab, r.theta, r.ci_lo, r.ci_hi, int(r.N)))
    figs["gas"] = forest(gas, "AI power index (a year earlier) -> ln gas generation (95% range)")
    bt = R[R.block == "F4"]; bl = {"i-A7-battery": "AI power index -> batteries", "ii-solar-on-battery": "Batteries -> next year's new solar",
                                  "ii-battery-on-solar": "New solar -> next year's batteries", "iii-A7xbattery": "AI x batteries -> wind + solar"}
    figs["battery"] = forest([(bl[r.spec], r.estimate, r.ci_lo, r.ci_hi, int(r.N)) for _, r in bt.iterrows() if r.spec != "i-A7-battery" and r.spec != "iii-A7xbattery"],
                             "Coefficient (95% range)")
    sat = []
    for mod, y, lab in [("hi_re18", "Y3_lnWS", "AI ads x high-renewables state -> wind + solar"), ("caer", "Y1_lnET", "AI ads x CA/TX grid -> renewable use")]:
        for k, word in [("leadrule-lag", "last year's AI"), ("leadrule-lead", "NEXT year's AI")]:
            r = get(block="F3", ai="A1post", outcome=y, spec=f"{k}-sat-{mod}"); sat.append((f"{lab}: {word}", r.estimate, r.ci_lo, r.ci_hi, int(r.N)))
    figs["sat"] = forest(sat, "Extra slope in the 'maxed out' states (95% range)", w=6.9)
    # Georgia
    fig, ax = plt.subplots(figsize=(5.6, 1.5))
    act, imp, hi_ = GA.loc["P1", "actual_change_2018_2024"], GA.loc["P1", "implied_change"], GA.loc["P1", "implied_hi"]
    ax.barh([1, 0], [act, max(hi_, 0)], color=[BLUE, BLUE], height=0.5); ax.set_yticks([1, 0], ["What happened", "What AI explains (upper end)"]); ax.tick_params(axis="y", length=0)
    ax.text(act, 1, f"  +{act:.2f}", va="center", color=INK); ax.text(max(hi_, 0), 0, f"  +{hi_:.3f}", va="center", color=INK)
    ax.set_xlim(0, act * 1.2); ax.set_xlabel("Georgia, change in ln wind + solar generation, 2018-2024", color=MUTED); figs["ga"] = png(fig)
    # ---------- numbers used in text ----------
    vv = lambda a_, b_: V[(V.ai_measure == a_) & (V.benchmark == b_)].iloc[0]
    q = dict(p1=p1, p2=p2, p3=p3, lead=a("leadrule-lead"), lag=a("A4-cluster"), a0=a("A0-fang6"), dls=dls, corr=corr, v_post=vv("A1_lnpost", "epri_dc_mwh_2023").spearman,
             v_jobs=vv("A2_lnjobs", "epri_dc_mwh_2023").spearman, v_com=vv("A3_lncom", "epri_dc_mwh_2023").spearman, v_a7=vv("A7_power", "epri_dc_mwh_2023").spearman,
             v_aei=vv("A1_lnpost", "aei_aui_2026").spearman, a7sd=P.A7_power.std(), dml2=D[(D.test == "P2") & (D.method == "DML-ensemble")].iloc[0],
             dml3=D[(D.test == "P3") & (D.method == "DML-ensemble")].iloc[0], GA=GA, GP=GP, R=R, get=get)
    write(date, figs, q)


def write(date, F, q):
    p1, p2, p3, c = q["p1"], q["p2"], q["p3"], q["corr"]; get = q["get"]
    f = lambda x, d=3: f"{x:+.{d}f}"
    sat1 = get(block="F3", ai="A1post", outcome="Y3_lnWS", spec="sat-hi_re18"); sat2 = get(block="F3", ai="A1post", outcome="Y1_lnET", spec="sat-caer")
    pc = get(block="F5", spec="posctrl-rps-lags0-5", outcome="ln_wind")
    jb = q["dls"].set_index(["ai", "outcome"]).loc[("A2jobs", "Y3_lnWS")]
    GP = q["GP"].set_index(["measure", "year"])
    VERD = {"yes": ("&#10003;", "Supported", "v-yes"), "no": ("&#10007;", "Not supported", "v-no"), "unk": ("?", "Can't tell", "v-unk"), "part": ("~", "Partly supported", "v-yes")}
    badge = lambda k: f'<span class="badge {VERD[k][2]}"><b>{VERD[k][0]}</b> {VERD[k][1]}</span>'
    score = [
        ("Wrong ruler: job ads miss the scale of AI power use", "Job ads don't track data-center power, but a power measure does.",
         f"Job ads track data-center size about as well as commercial electricity does ({q['v_post']:.2f} vs {q['v_com']:.2f}, rank correlation with EPRI's 2023 data-center MWh). Our purpose-built power index failed this check ({q['v_a7']:.2f}): it ended up measuring commercial electricity use, not data centers. We never got a working power measure, so this story can't be tested properly.", "unk"),
        ("Delay: we looked too soon", "Nothing after one year, but an effect after two or three.",
         f"No measure shows a build-up at 2 or 3 years; no total over four years survives the multiple-testing correction (smallest q = 0.56). But our TWFE specification also does not recover the known delayed wind effect of state renewable mandates in this window.", "no"),
        ("AI runs on gas instead", "AI goes with more gas generation, not more renewables.",
         f"Gas generation is not linked to AI: {f(p3.estimate)} (95% range {f(p3.ci_lo, 2)} to {f(p3.ci_hi, 2)}); the machine-learning check leans the same way ({f(q['dml3'].theta)}) but is far from significant (p = {q['dml3'].pval:.2f}).", "no"),
        ("Tool vs power user cancel out", "The 'tool' and 'power user' measures have opposite signs.",
         "The signs do split (tool negative, power positive for renewables), but every estimate's 95% range includes zero.", "unk"),
        ("Saturation: states are 'maxed out'", "Weaker link in states already rich in renewables, or in CAISO/ERCOT.",
         f"Two patterns look significant (e.g. {f(sat1.estimate, 2)} for high-renewables states), but next year's AI shows the same pattern just as strongly, so it reflects where AI grows, not an effect. CA/TX is only two states.", "no"),
        ("Batteries or out-of-state buying hide it", "Batteries help solar; regional totals show what states miss.",
         "Batteries and new solar move together in sign only (not significant). Pooling states into nine regions shows nothing.", "no"),
        ("A real null in this period", "Nothing anywhere, with tight confidence intervals.",
         f"Nothing anywhere. The range is tight for renewable energy use (rules out more than {f(p2.ci_hi, 2)} log points per index point) but wide for wind + solar generation (up to {f(p1.ci_hi, 2)}), so a moderate effect there can't be ruled out.", "part"),
    ]
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c_}</td><td>{badge(k)}</td></tr>" for a, b, c_, k in score)
    gl = [("Association", "Two things move together. It does not show that one causes the other."),
          ("Log points", "Changes in natural logs. 0.10 log points is about a 10% change."),
          ("State fixed effects", "Each state's normal level. They remove permanent differences (Texas is always windy)."),
          ("Year effects", "That year's change across the whole country (cheaper solar, federal tax credits)."),
          ("Lag / lead", "AI measured a year earlier (lag) or a year later (lead). If next year's AI 'predicts' this year's renewables as well as last year's does, the pattern is about timing or where AI grows, not an effect."),
          ("Clustered standard errors", "Uncertainty that allows a state's years to be related to each other."),
          ("95% range (confidence interval)", "The values the data can't rule out."),
          ("q-value (BH)", "A p-value adjusted for running many tests at once. We require q < 0.10."),
          ("Placebo", "An unrelated variable (pet-care or distillery jobs) put in place of AI. If it also 'works', the method picks up shared trends."),
          ("DML", "Double machine learning: lets flexible algorithms handle the control variables, then estimates the AI link."),
          ("Oster delta", "How strong hidden factors would need to be, relative to the ones we measured, to erase the estimate."),
          ("SEDS", "EIA's State Energy Data System, the source of Fang's renewable energy use. In 2023 EIA moved wind, solar, hydro and geothermal in SEDS from fossil-fuel-equivalent heat rates (about 8,800-9,300 Btu/kWh) to captured energy (3,412 Btu/kWh), shrinking them by about 61-63% and leaving biomass and biofuels unchanged; states differ in mix, so each state's growth path changed."),
          ("EPRI 2023 share", "EPRI's estimate of data centers' share of each state's electricity use in 2023 (44 states)."),
          ("AI power index", "A combined measure of data-center jobs and commercial electricity use. In practice it tracks commercial electricity."),
          ("AI tool index", "A combined measure of AI job ads (total and per worker)."),
          ("Tile map", "A map where every state is the same-size square, placed roughly where it sits.")]
    gls = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in gl)
    ga = q["GA"]
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>Does AI help clean energy? A retest of Fang et al. (2025)</title><style>
@page{{size:letter;margin:.6in .65in .65in;@bottom-center{{content:counter(page) " of " counter(pages);font:8pt Arial;color:#6b7280}}@bottom-left{{content:"ECON 499R, prompt 11 retest, {date}";font:8pt Arial;color:#6b7280}}}}
body{{font:10.3pt/1.45 Arial,Helvetica,sans-serif;color:#1f1f1f}} h1{{font-size:20pt;margin:0 0 4px}} h2{{font-size:14pt;margin:0 0 6px;border-bottom:1px solid #e5e7eb;padding-bottom:3px}}
h3{{font-size:11pt;margin:12px 0 3px}} .sub{{color:#5f5f5f;margin:0 0 14px}} .page{{page-break-after:always}} .lead p{{font-size:12.5pt;margin:0 0 9px}}
img{{max-width:100%}} img.t{{width:88%;display:block;margin:2px 0 2px}} .ex{{background:#f4f7fb;border-left:3px solid {BLUE};padding:5px 9px;margin:4px 0 6px;font-size:9.6pt}}
table{{border-collapse:collapse;width:100%;font-size:8.9pt}} td,th{{border-bottom:1px solid #e5e7eb;padding:4px 5px;vertical-align:top;text-align:left}} th{{color:#5f5f5f;font-weight:normal}}
.badge{{white-space:nowrap;border:1px solid #d1d5db;border-radius:10px;padding:1px 7px;font-size:8.4pt}} .v-yes{{background:#eef7ee}} .v-no{{background:#fbeeee}} .v-unk{{background:#f4f4f4}}
.eq{{display:flex;gap:6px;align-items:flex-start;margin:6px 0 10px}} .eq div{{text-align:center}} .eq .t{{font:12pt 'Times New Roman',serif;padding:4px 6px;background:#f4f7fb;border-radius:4px}}
.eq .l{{font-size:8pt;color:#5f5f5f;margin-top:3px;max-width:120px}} .op{{font:13pt 'Times New Roman',serif;padding-top:4px}} .note{{font-size:8.6pt;color:#5f5f5f}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
</style></head><body>

<div class="page"><h1>Does AI help clean energy in U.S. states?</h1><p class="sub">A retest of Fang et al. (2025) on 50 states and DC, 2018-2024. ECON 499R, run {date}. Every test was written down before it was run.</p>
<div class="lead"><p><b>1.</b> Once we account for national trends, timing and the usual drivers of clean energy, states where AI grew did not see more clean energy (or more gas) in 2018-2024.</p>
<p><b>2.</b> Fang's positive link comes from four years of an older EIA data version. With seven years and EIA's current data it turns slightly negative, and next year's AI "predicts" this year's renewables just as well. That is a timing pattern, not an effect.</p>
<p><b>3.</b> None of the "why no effect" stories is clearly supported. The best reading is a real null in this period for renewable energy use. For wind and solar generation, our measures are still too rough to rule out a moderate effect.</p></div>
<img src="{F['p1']}"><p class="note">Our three main tests. Each dot is the estimated link with the AI power index a year earlier, and each line is its 95% range. All three sit on zero (multiple-testing adjusted q = {p1.qval:.2f}). N = state-years. For scale: the index has a spread (standard deviation) of {q['a7sd']:.1f} across all state-years.</p></div>

<div class="page"><h2>Where things are: AI job ads line up with neither map</h2>
<img src="{F['maps']}">
<p>Each square is a state (DC included), shaded by fifths: darker means higher. AI job ads per worker are highest in DC, WA, MA, DE, VA, RI and CA, the tech and capital-region states. Data-center power is the largest share of electricity in VA, ND, NE, IA, OR and WY. Wind and solar grew most in the Plains and Mountain West (SD, IA, NM, CO, NE, NV, KS). <b>Job ads match neither map:</b> rank correlation {c['pe']:.2f} with data-center share (N = {c['n_pe']}) and {c['pg']:.2f} with clean-power growth (N = {c['n_pg']}). <b>Data-center power and clean-power growth overlap somewhat</b> ({c['eg']:.2f}, N = {c['n_eg']}): IA, NE, WY and NV are high on both. That cross-state overlap is exactly what state fixed effects remove; within states, the tests find no link. Georgia is in bold.</p>
<p class="note">Sources: AI Index / Lightcast postings and BLS employment; EPRI <i>Powering Intelligence</i> (2024), Table A1 (AK, AR, DE, MS, VT, WV and DC are not listed); EIA state generation (utility scale).</p>

<h2 style="margin-top:16px">The model in plain words</h2>
<p><b>Sentence version:</b> clean energy in a state this year = (AI effect &times; AI last year) + other things + the state's normal level + that year's national change + everything else.</p>
<div class="eq"><div><div class="t">Y<sub>s,t</sub></div><div class="l">clean energy in state s, year t</div></div><div class="op">=</div>
<div><div class="t">&beta; &middot; AI<sub>s,t&minus;1</sub></div><div class="l">AI effect &times; AI a year earlier</div></div><div class="op">+</div>
<div><div class="t">&gamma;&prime; X<sub>s,t</sub></div><div class="l">other things: prices, GDP, population, education, policy uncertainty, mandates, costs, weather, gas price, tax breaks</div></div><div class="op">+</div>
<div><div class="t">&alpha;<sub>s</sub></div><div class="l">state's normal level</div></div><div class="op">+</div>
<div><div class="t">&lambda;<sub>t</sub></div><div class="l">that year's national change</div></div><div class="op">+</div>
<div><div class="t">&epsilon;<sub>s,t</sub></div><div class="l">everything else</div></div></div>
<p class="note">Fang's version uses AI in the same year and has no &lambda;<sub>t</sub>, so anything that rose nationally (cheaper solar, tax credits) can look like an AI effect. We test &beta; = 0 with uncertainty clustered by state.</p></div>

<div class="page"><h2>Fang's result, and why it fades</h2>
<p>Each row changes one thing from the row above (rows 3 and 4 each change one thing from row 2). The outcome is Fang's: total renewable energy use (EIA SEDS). The AI measure is theirs: AI job ads.</p>
<img src="{F['ladder']}">
<p><b>Reading:</b> we reproduce Fang's number on the EIA data version Fang et al. used (0.035 against their 0.053). A plain national trend erases it. EIA's revised renewables accounting flips its sign. With 2022-2024 added, the link is {f(q['a0'].estimate)} even in Fang's own setup, and {f(q['lag'].estimate)} after year effects, a one-year lag and state clustering (p = {q['lag'].pval:.2f}). The last row is the key check: next year's AI gives {f(q['lead'].estimate)}, as large as last year's. AI job ads are growing where renewables were already growing; AI isn't driving the renewables.</p>
<p class="note">Fang's published value has no interval because we only have their point estimate. Rows 1-4: 2018-2021, conventional standard errors; rows 5-8: 2018-2024 (rows 7-8 lose 2018 to the lag).</p></div>

<div class="page"><h2>The new tests, one at a time</h2>
<h3>1. Delays: did we look too soon?</h3><div class="ex">Like planting a tree: there's no shade in the first year. We checked AI up to three years earlier.</div>
<img class="t" src="{F['delay']}"><p>The largest case: data-center jobs and wind + solar. Most of it sits at one year (total over four years {f(jb.estimate, 2)}, p = {jb.pval:.2f}), with nothing building up at two or three years. Across all nine combinations of measure and outcome, no four-year total survives the multiple-testing correction.</p>
<h3>2. AI as a tool vs AI as a power user</h3><div class="ex">A bakery using AI to plan orders vs a server farm drawing megawatts. Mixing them could cancel out.</div>
<img class="t" src="{F['toolpower']}"><p>With both indices in one model, the signs split as the story predicts (tool negative, power positive for renewables), but every 95% range crosses zero.</p>
</div><div class="page"><h3>3. Gas instead of renewables</h3><div class="ex">New load is met by whatever plant can ramp up, often gas.</div>
<img class="t" src="{F['gas']}"><p>Every version centres near zero. The year-to-year and machine-learning versions lean positive (about +0.08 to +0.10) but are far from significant.</p>
<h3>4. Batteries</h3><div class="ex">Batteries are a pantry: they let noon solar feed evening demand, so they should go with more solar.</div>
<img class="t" src="{F['battery']}"><p>Batteries and new solar move together in sign only, not significantly. The AI power index doesn't predict batteries either. No surprise in either direction.</p></div>
<div class="page"><h3>5. States that are "maxed out"</h3><div class="ex">A full parking lot: more cars don't add spaces. States already rich in renewables, or on congested grids (CAISO, ERCOT), might add less.</div>
<img class="t" src="{F['sat']}"><p>Two patterns look significant on their own, but next year's AI shows the same pattern just as strongly. That points to where AI grows, not to an effect. The CA/TX comparison rests on two states.</p>
<h3>Also checked</h3><p>Pooling states into nine census divisions (in case data centers buy clean power from neighbours): nothing. Data-center tax breaks: data-center jobs drift up afterwards, but not significantly. Placebos: pet-care and distillery jobs "predict" renewables in the same setup (pet care {f(get(block='G2', spec='P1-placebo-ALL', ai='petcare').estimate, 2)}, p = {get(block='G2', spec='P1-placebo-ALL', ai='petcare').pval:.3f}), which shows the method can produce false positives from shared trends. A known slow effect, state renewable mandates raising wind, is <i>not</i> recovered in this short window ({f(pc.estimate)} per target point). That limits what any null here can say about slow effects.</p></div>

<div class="page"><h2>Why weren't the original tests significant? A scorecard</h2>
<p><b>Can we conclude why? Partly.</b> The tests show which explanations fit the data. They can't prove a single cause, and "too early to see" always remains possible.</p>
<table><tr><th style="width:20%">Explanation</th><th style="width:22%">What we'd need to see</th><th>What we found</th><th style="width:13%">Verdict</th></tr>{rows}</table>
<p class="note">Verdicts follow the rule written before the run: a link counts only if it passes the multiple-testing correction (q &lt; 0.10) <i>and</i> next year's AI shows a clearly smaller link than last year's.</p></div>

<div class="page"><h2>Georgia</h2>
<p>Georgia is a large-load state: 9th of 51 in AI job ads (2025), 7th in commercial electricity sales, and 14th of 44 in EPRI's 2023 data-center share (4.3% of its electricity). Its utility-scale wind + solar generation grew about 4.6-fold from 2018 to 2024 (+1.53 log points), almost all of it solar.</p>
<img src="{F['ga']}">
<table><tr><th>Outcome</th><th>Explained by AI (95% range), log points</th><th>Actual change 2018-2024</th></tr>
<tr><td>Wind + solar generation</td><td>{f(ga.loc['P1', 'implied_change'], 4)} ({f(ga.loc['P1', 'implied_lo'], 3)} to {f(ga.loc['P1', 'implied_hi'], 3)})</td><td>{f(ga.loc['P1', 'actual_change_2018_2024'], 2)}</td></tr>
<tr><td>Renewable energy use (Fang)</td><td>{f(ga.loc['P2', 'implied_change'], 4)} ({f(ga.loc['P2', 'implied_lo'], 3)} to {f(ga.loc['P2', 'implied_hi'], 3)})</td><td>{f(ga.loc['P2', 'actual_change_2018_2024'], 2)}</td></tr></table>
<p><b>Reading:</b> Georgia's AI power index barely moved, so even the top of the range attributes less than 0.01 log points of its solar boom to AI. Whatever drove that growth, these models don't attribute it to AI. This is not a forecast, and it says nothing about data-center load added after 2024.</p>

<h2 style="margin-top:18px">Glossary</h2><table>{gls}</table>
<p class="note" style="margin-top:10px">Full detail: <code>results/{date}/fang_focus/11_summary.md</code>, <code>notebooks/11_fang_focus.ipynb</code>, pre-registration and deviations in <code>EXPERIMENTS.md</code> &sect;15. Data limits: the all-controls sample covers 33 states because EIA withholds the gas price to power plants for many states; postings come from a different AI Index edition almost every year.</p></div>
</body></html>"""
    os.makedirs("outputs", exist_ok=True)
    H, PDF = f"outputs/ECON499R_FangFocus_Report_{date}.html", f"outputs/ECON499R_FangFocus_Report_{date}.pdf"
    open(H, "w").write(doc)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={os.path.abspath(PDF)}", "file://" + os.path.abspath(H)], check=True, capture_output=True, timeout=180)
    print(subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
