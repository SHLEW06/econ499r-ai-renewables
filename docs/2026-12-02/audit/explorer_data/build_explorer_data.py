"""Build the data files for the interactive results explorer.

Every estimate is parsed from results/2026-12-02/finalize/paper_numbers.md or
results/2026-12-02/finalize/part3_reporting.csv; nothing is retyped. State and
Georgia figures come from repo exports. Writes JSON files {rows, meta}, each
carrying this script's own text.

Usage: python build_explorer_data.py <repo_root> <out_dir>
"""
import json
import math
import re
import sys
from pathlib import Path

import pandas as pd

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
CODE = Path(__file__).read_text(encoding="utf-8")


def clean(v):
    if v is None:
        return None
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return None
    if hasattr(v, "item"):
        v = v.item()
        if isinstance(v, float) and math.isnan(v):
            return None
    return v


def write(name, rows, inputs):
    rows = [{k: clean(v) for k, v in r.items()} for r in rows]
    meta = [{"label": "build_explorer_data.py", "value": CODE, "type": "code", "lang": "python"},
            {"label": "Input", "value": "; ".join(inputs)}]
    (OUT / name).write_text(json.dumps({"rows": rows, "meta": meta}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", name, len(rows))


# ---------------------------------------------------------------- estimates
PN = ROOT / "results/2026-12-02/finalize/paper_numbers.md"
pn = {}
for line in PN.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) >= 9 and cells[0].isdigit():
        pn[int(cells[0])] = cells

NUM = r"[+\-−]?\d*\.?\d+(?:e[+\-]?\d+)?"


def num(s):
    return float(s.replace("−", "-"))


def parse(row):
    c = pn[row]
    est_txt, ci_txt, n_txt = c[3], c[4], c[5]
    m = re.match(NUM, est_txt)
    out = {"pn_row": row, "section": c[1], "quantity": c[2], "estimate_text": est_txt,
           "estimate": num(m.group(0)) if m else None, "ci_text": ci_txt, "n_text": n_txt,
           "sample": c[6], "source_file": c[7]}
    ci = re.search(rf"\[({NUM}),\s*({NUM})\]", ci_txt)
    out["ci_lo"], out["ci_hi"] = (num(ci.group(1)), num(ci.group(2))) if ci else (None, None)
    p = re.search(rf"p\s*(<)?\s*({NUM})", ci_txt)
    out["p"] = num(p.group(2)) if p else None
    out["p_text"] = ("<" if p and p.group(1) else "") + (p.group(2) if p else "")
    q = re.search(rf"q\s*(<)?\s*({NUM})", ci_txt)
    out["q"] = num(q.group(2)) if q else None
    nm = re.match(r"(\d+)", n_txt)
    out["n"] = int(nm.group(1)) if nm else None
    st = re.search(r"\((\d+)\)", n_txt)
    out["states"] = int(st.group(1)) if st else None
    return out


# key -> (pn row, group, plain label)
SPEC = {
    # Fang replication ladder
    "fang_pub": (13, "ladder", "Fang et al. (2025), as published (2018–2021, older EIA data)"),
    "fang_june23": (145, "ladder", "Our rerun: same model, same EIA release (June 2023)"),
    "fang_current": (150, "ladder", "Same model, current EIA data"),
    "fang_extended": (20, "ladder", "Same model, longer window (2018–2024)"),
    "our_design": (14, "ladder", "Our design: year effects, AI a year earlier, clustered, 2019–2024"),
    "fang_rebuilt": (204, "fang", "Current data with the old EIA accounting rebuilt"),
    "fang_share_accounting": (206, "fang", "Share of the move explained by the accounting change"),
    "fang_trend": (18, "fang", "Fang's model plus one linear trend"),
    "placebo_petcare": (19, "fang", "Pet-care jobs placebo in Fang's model"),
    "epu_none": (146, "epu", "Without policy uncertainty"),
    "epu_state": (147, "epu", "State policy uncertainty"),
    "epu_national": (148, "epu", "National policy uncertainty"),
    "epu_both": (149, "epu", "State + national policy uncertainty"),
    # timing demo (renewable share, data-center jobs)
    "h1_lag": (1, "timing", "Last year's data-center jobs, alone"),
    "h1_lead": (4, "timing", "Next year's data-center jobs, alone"),
    "h1_joint_lag": (5, "timing", "Last year's jobs, with next year's in the same model"),
    "h1_joint_lead": (6, "timing", "Next year's jobs, with last year's in the same model"),
    # scorecard estimates and their lag / lead / q rows
    "sc_bridge_jobs": (15, "score", ""), "q_bridge_jobs": (184, "aux", ""),
    "sc_bridge_post": (14, "score", ""), "q_bridge_post": (180, "aux", ""),
    "q_h1": (196, "aux", ""),
    "sc_post_all": (120, "score", ""), "lead_post_all": (121, "aux", ""), "q_post_all": (156, "aux", ""),
    "sc_p1": (52, "score", ""), "lag_p1": (54, "aux", ""), "lead_p1": (55, "aux", ""),
    "sc_p2": (57, "score", ""), "lag_p2": (59, "aux", ""), "lead_p2": (60, "aux", ""),
    "sc_p3": (62, "score", ""), "lag_p3": (64, "aux", ""), "lead_p3": (65, "aux", ""),
    "sc_a5_p1": (108, "score", ""), "lead_a5_p1": (110, "aux", ""),
    "sc_a5_p2": (112, "score", ""), "lead_a5_p2": (114, "aux", ""),
    "sc_a5_p3": (116, "score", ""), "lead_a5_p3": (118, "aux", ""),
    # validation of AI measures against EPRI's 2023 data-center MWh
    "val_jobs": (35, "validation", "Data-center jobs"),
    "val_post": (32, "validation", "AI job postings"),
    "val_power": (46, "validation", "AI power index"),
    "val_post_anthropic": (34, "validation", "AI job postings vs Anthropic usage"),
    # minimum detectable effects
    "mde_p1": (69, "mde", "Wind + solar (AI power index)"),
    "mde_p2": (70, "mde", "Total renewables (AI power index)"),
    "mde_p3": (71, "mde", "Gas (AI power index)"),
    "mde_a5": (72, "mde", "Wind + solar (EPRI share, per point)"),
    # leave one state out
}

# scorecard rows: key, order, AI measure, outcome, lag key, lead key, q key
SCORE = [
    ("h1_lag", 1, "Data-center jobs", "Renewable share of generation", "h1_joint_lag", "h1_joint_lead", "q_h1"),
    ("sc_bridge_jobs", 2, "Data-center jobs", "Total renewable use", "", "", "q_bridge_jobs"),
    ("sc_bridge_post", 3, "AI job postings", "Total renewable use", "", "", "q_bridge_post"),
    ("sc_post_all", 4, "AI job postings, all controls", "Total renewable use", "sc_post_all", "lead_post_all", "q_post_all"),
    ("sc_p1", 5, "AI power index", "Wind + solar generation", "lag_p1", "lead_p1", "sc_p1"),
    ("sc_p2", 6, "AI power index", "Total renewable use", "lag_p2", "lead_p2", "sc_p2"),
    ("sc_p3", 7, "AI power index", "Gas generation", "lag_p3", "lead_p3", "sc_p3"),
    ("sc_a5_p1", 8, "EPRI data-center share × after 2022", "Wind + solar generation", "sc_a5_p1", "lead_a5_p1", "sc_a5_p1"),
    ("sc_a5_p2", 9, "EPRI data-center share × after 2022", "Total renewable use", "sc_a5_p2", "lead_a5_p2", "sc_a5_p2"),
    ("sc_a5_p3", 10, "EPRI data-center share × after 2022", "Gas generation", "sc_a5_p3", "lead_a5_p3", "sc_a5_p3"),
]
score_by_key = {s[0]: s for s in SCORE}

rows = []
for key, (r, group, label) in SPEC.items():
    d = parse(r)
    d.update({"key": key, "group": group, "label": label})
    s = score_by_key.get(key)
    d.update({"sc_order": s[1] if s else None, "sc_measure": s[2] if s else None, "sc_outcome": s[3] if s else None,
              "lag_key": s[4] if s else None, "lead_key": s[5] if s else None, "q_key": s[6] if s else None})
    rows.append(d)

# Georgia attribution inputs from part3_reporting.csv
p3 = pd.read_csv(ROOT / "results/2026-12-02/finalize/part3_reporting.csv").set_index("tag")
GA = {"ga_delta_ai_lag": "Rise in data-center jobs per 1,000 workers (lagged)",
      "ga_solar_coef_ci_lo": "Coefficient, low end of 95% CI", "ga_solar_coef_ci_hi": "Coefficient, high end of 95% CI",
      "ga_implied_lo": "Implied change, low end (share)", "ga_implied_hi": "Implied change, high end (share)",
      "ga_actual_change": "Actual solar share rise (share)", "ga_at_most": "Most AI could explain (share of the rise)"}
for tag, label in GA.items():
    rows.append({"key": tag, "group": "georgia", "label": label, "estimate": float(p3.loc[tag, "value"]),
                 "estimate_text": str(p3.loc[tag, "value"]), "source_file": "results/2026-12-02/finalize/part3_reporting.csv",
                 "pn_row": None})
write("estimates.json", rows, [str(PN.relative_to(ROOT)), "results/2026-12-02/finalize/part3_reporting.csv"])

# ---------------------------------------------------------------- states
FF = ROOT / "results/2026-11-26/fang_focus"
m = pd.read_csv(FF / "map_data.csv")
panel = pd.read_csv(FF / "tables/ff_analysis_panel_11b.csv", low_memory=False).copy()
panel["ws"] = (panel.gen_wind_mwh + panel.gen_solar_mwh) / panel.gen_total_mwh * 100
ws = panel.pivot(index="state", columns="year", values="ws")
seds = pd.read_csv(ROOT / "data/seds_old_basis.csv")
s21 = seds[seds.year == 2021].set_index("state")
shrink = (1 - s21.re_bbtu_current / s21.re_bbtu_rebuilt) * 100
srows = []
for _, r in m.iterrows():
    a = r["abbr"]
    srows.append({
        "abbr": a, "state": r["state"],
        "dc_share_2023_pct": r["epri_dc_share_2023"],
        "dc_jobs_per1000_2018": r["dc_jobs_per1000_2018"],
        "dc_jobs_per1000_2025": r["dc_jobs_per1000_latest"],
        "ai_postings_growth_pct": r["ai_postings_growth_pct"],
        "ws_share_2018_pct": ws.loc[a, 2018] if a in ws.index else None,
        "ws_share_2025_pct": ws.loc[a, 2025] if a in ws.index else None,
        "ws_gain_pts": (ws.loc[a, 2025] - ws.loc[a, 2018]) if a in ws.index else None,
        "renew_share_2025_pct": r["renew_share_latest"] * 100 if pd.notna(r["renew_share_latest"]) else None,
        "seds_shrink_2021_pct": shrink.get(a),
        "battery_mw_2025": r["battery_mw_latest"],
        "rps_target_2025_pct": r["rps_target_latest"],
    })
write("states.json", srows, ["results/2026-11-26/fang_focus/map_data.csv",
                             "results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv (EIA generation)",
                             "data/seds_old_basis.csv (2021)"])

# ---------------------------------------------------------------- Georgia
g = pd.read_csv(ROOT / "final_report/figure_data/georgia_generation_by_source_2015_2025.csv").set_index("year")
groups = {"Natural gas": ["Natural Gas"], "Nuclear": ["Nuclear"], "Coal": ["Coal"],
          "Solar": ["Solar Thermal and Photovoltaic"], "Biomass": ["Wood and Wood Derived Fuels", "Other Biomass"],
          "Hydro": ["Hydroelectric Conventional"]}
grows = []
for yr in g.index:
    for k, cols in groups.items():
        grows.append({"year": int(yr), "source": k, "mwh": float(g.loc[yr, cols].sum()),
                      "share_pct": float(g.loc[yr, cols].sum() / g.loc[yr, "Total"] * 100)})
write("georgia_mix.json", grows, ["final_report/figure_data/georgia_generation_by_source_2015_2025.csv (EIA net generation by state, total electric power industry)"])

jobs = panel[panel.year.between(2015, 2024)][["state", "year", "ai_dc_per1000"]].dropna()
jobs["rank"] = jobs.groupby("year").ai_dc_per1000.rank(ascending=False, method="min")
gj = jobs[jobs.state == "GA"].sort_values("year")
write("georgia_jobs.json", [{"year": int(r.year), "dc_jobs_per1000": r.ai_dc_per1000, "rank": int(r["rank"])}
                            for _, r in gj.iterrows()],
      ["results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv (BLS QCEW 518210, private, per 1,000 workers)"])

# ---------------------------------------------------------------- EIA heat rates
hr = seds.groupby("year").hr_kbtu_kwh.first()
write("seds_rates.json", [{"year": int(y), "btu_per_kwh": float(v) * 1000, "basis": "Old rule (fossil-equivalent)"}
                          for y, v in hr.items()] + [{"year": None, "btu_per_kwh": 3412.0, "basis": "New rule (captured energy)"}],
      ["data/seds_old_basis.csv"])
print("done")
