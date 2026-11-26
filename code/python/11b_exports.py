#!/usr/bin/env python3
"""Prompt 11b exports and plots (EXPERIMENTS.md section 15.10, X12, X13, X15).

Usage: python3 code/python/11b_exports.py <date YYYY-MM-DD>

Writes results/<date>/fang_focus/map_data.csv, national_trends.csv, EXPORTS_README.md and
figures/{x12_loo_dotplot,x12_loo_dotplot_all11b,x13_rps_lags,x10_primary_A5_A1}.png. Missing values stay blank.
"""
import os, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, GREY, INK, MUTED = "#2a78d6", "#9a9a9a", "#1f1f1f", "#5f5f5f"
plt.rcParams.update({"font.family": "Arial", "font.size": 8.5, "axes.edgecolor": "#c8c8c8", "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False})
NAMES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
         "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
         "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi",
         "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
         "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
         "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
         "WI": "Wisconsin", "WY": "Wyoming"}
LATEST = 2025


def growth(a, b):
    return np.where((a > 0) & a.notna() & b.notna(), (b / a - 1) * 100, np.nan)


def main(date):
    base = f"results/{date}/fang_focus"; T = f"{base}/tables"; F = f"{base}/figures"; os.makedirs(F, exist_ok=True)
    P = pd.read_csv(f"{T}/ff_analysis_panel_11b.csv")
    iso = pd.read_csv("data/ff11b_iso.csv")[["state", "iso"]]
    loo = pd.read_csv(f"{T}/x12_leave_one_state_out.csv")
    y = lambda yr: P[P.year == yr].set_index("state")
    a, b, e = y(2018), y(LATEST), y(2023)
    ws18, ws25 = a.gen_wind_mwh + a.gen_solar_mwh, b.gen_wind_mwh + b.gen_solar_mwh
    m = pd.DataFrame({"state": [NAMES[s] for s in a.index], "abbr": a.index, "census_region": a.census_region, "census_division": a.division})
    m = m.merge(iso.rename(columns={"state": "abbr"}), on="abbr", how="left").set_index("abbr", drop=False)
    m["ai_postings_2018"] = a.ai_postings; m["ai_postings_latest"] = b.ai_postings; m["ai_postings_growth_pct"] = growth(a.ai_postings, b.ai_postings)
    m["dc_jobs_per1000_2018"] = a.ai_dc_per1000; m["dc_jobs_per1000_latest"] = b.ai_dc_per1000
    m["commercial_sales_growth_pct_2018_latest"] = growth(a.sales_com_mwh, b.sales_com_mwh)
    m["epri_dc_share_2023"] = e.epri_dc_pct_ec_2023
    m["renew_share_2018"] = a.renew_share; m["renew_share_latest"] = b.renew_share
    m["wind_solar_gen_growth_pct"] = growth(ws18, ws25); m["gas_gen_growth_pct"] = growth(a.gen_gas_mwh, b.gen_gas_mwh)
    m["battery_mw_latest"] = b.battery_mw; m["rps_target_latest"] = b.rps_target
    l = loo[(loo.ctrlset == "ALL-11b-noD6") & (loo.ai == "A5epri") & (loo.test == "P1")].set_index("dropped").beta_drop
    m["p1_beta_drop_state"] = m.abbr.map(l)
    m = m.reset_index(drop=True)
    assert len(m) == 51 and m.abbr.is_unique
    m.to_csv(f"{base}/map_data.csv", index=False, na_rep="")
    # national trends
    rows = []
    for yr in range(2015, LATEST + 1):
        x = P[P.year == yr]
        def tot(c):
            n = x[c].notna().sum(); return (x[c].sum() if n == 51 else np.nan), n
        r = {"year": yr}
        for c, lab in [("ai_postings", "ai_postings"), ("dc_jobs", "dc_jobs"), ("sales_com_mwh", "commercial_sales_mwh"), ("gen_gas_mwh", "gas_gen_mwh"), ("battery_mw", "battery_mw")]:
            r[lab], r[f"n_states_{lab}"] = tot(c)
        ws = x.gen_wind_mwh + x.gen_solar_mwh; r["wind_solar_gen_mwh"], r["n_states_wind_solar_gen_mwh"] = (ws.sum() if ws.notna().sum() == 51 else np.nan), ws.notna().sum()
        rows.append(r)
    nt = pd.DataFrame(rows)[["year", "ai_postings", "dc_jobs", "commercial_sales_mwh", "wind_solar_gen_mwh", "gas_gen_mwh", "battery_mw",
                             "n_states_ai_postings", "n_states_dc_jobs", "n_states_commercial_sales_mwh", "n_states_wind_solar_gen_mwh", "n_states_gas_gen_mwh", "n_states_battery_mw"]]
    nt.to_csv(f"{base}/national_trends.csv", index=False, na_rep="")
    print(nt.to_string()); print(m.head(3).T.to_string())
    # ---- X12 dot plots ----
    for cs, fn in [("ALL-11b-noD6", "x12_loo_dotplot"), ("ALL-11b", "x12_loo_dotplot_all11b")]:
        fig, axs = plt.subplots(2, 3, figsize=(10, 6.2))
        for i, (ai, lab) in enumerate([("A5epri", "EPRI data-center share (A5)"), ("A1post", "ln AI job ads (A1)")]):
            for j, (t, ol) in enumerate([("P1", "wind + solar gen"), ("P2", "renewable use (ET)"), ("P3", "gas gen")]):
                ax = axs[i, j]; d = loo[(loo.ctrlset == cs) & (loo.ai == ai) & (loo.test == t)].sort_values("beta_drop").reset_index(drop=True)
                b0, se0 = d.beta_full.iloc[0], d.se_full.iloc[0]
                ax.axhspan(b0 - se0, b0 + se0, color="#eef3fb", zorder=0); ax.axhline(b0, color=BLUE, lw=1, ls="--", zorder=1); ax.axhline(0, color=GREY, lw=0.8, zorder=1)
                ax.plot(d.index, d.beta_drop, "o", ms=4, color=BLUE, mec="white", mew=0.6, zorder=3)
                for k, r in d[d.moves_gt_1se].iterrows():
                    ax.annotate(r.dropped, (k, r.beta_drop), xytext=(4, 0), textcoords="offset points", fontsize=8, color=INK, va="center", fontweight="bold")
                ax.set_xticks([]); ax.set_title(f"{t}: {lab} -> {ol}", fontsize=8.5, color=INK, loc="left")
                if j == 0: ax.set_ylabel("Estimate with one state dropped", color=MUTED)
                ax.text(0.01, 0.02, f"full sample {b0:+.3f} (dashed), +/-1 SE shaded; N={int(d.N_full.iloc[0])}", transform=ax.transAxes, fontsize=6.8, color=MUTED)
        fig.suptitle(f"Leave-one-state-out ({cs}); states sorted by estimate; bold labels move it by more than 1 SE", fontsize=9.5, x=0.01, ha="left", color=INK)
        fig.tight_layout(rect=(0, 0, 1, 0.96)); fig.savefig(f"{F}/{fn}.png", dpi=200); plt.close(fig)
    # ---- X13 RPS lags ----
    rl = pd.read_csv(f"{T}/x13_rps_lags_2005_2025.csv")
    fig, axs = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
    for ax, (o, lab) in zip(axs, [("ln_wind", "ln wind generation"), ("ln_ws", "ln wind + solar generation"), ("ln_solar", "ln solar generation")]):
        d = rl[rl.outcome == o]; ax.axhline(0, color=GREY, lw=0.8)
        ax.vlines(d.lag, d.ci_lo, d.ci_hi, color=BLUE, lw=2); ax.plot(d.lag, d.estimate, "o", ms=6, color=BLUE, mec="white", mew=1.2)
        ax.set_xticks(range(6), ["0", "1", "2", "3", "4", "5"]); ax.set_xlabel("Lag of the RPS target (years)", color=MUTED)
        ax.set_title(f"{lab} (N={int(d.N.iloc[0])}, {d.years.iloc[0]})", fontsize=8.5, loc="left", color=INK)
    axs[0].set_ylabel("Change per target point (log points)", color=MUTED)
    fig.tight_layout(); fig.savefig(f"{F}/x13_rps_lags.png", dpi=200); plt.close(fig)
    # ---- X10 primary with A5 and A1 ----
    r = pd.read_csv(f"{T}/ff11b_results.csv")
    sel = r[(r.block == "E11b") & r.spec.str.match(r"P[123]-a$") & r.ai.isin(["A5epri", "A1post"]) & r.ctrlset.isin(["ALL-11b", "ALL-11b-noD6"])].copy()
    nm = {"P1": "wind+solar", "P2": "renewable use", "P3": "gas gen"}; an = {"A5epri": "A5 EPRI share", "A1post": "A1 job ads"}
    sel["label"] = sel.apply(lambda q: f"{q.spec[:2]} {an[q.ai]} -> {nm[q.spec[:2]]}  [{q.ctrlset}]  (N={int(q.N)})", axis=1)
    for ai, fn in [("A5epri", "x10_primary_A5"), ("A1post", "x10_primary_A1")]:
        d = sel[sel.ai == ai].reset_index(drop=True); fig, ax = plt.subplots(figsize=(7.2, 0.4 * len(d) + 0.9)); yy = np.arange(len(d))[::-1]
        ax.axvline(0, color=GREY, lw=1); ax.hlines(yy, d.ci_lo, d.ci_hi, color=BLUE, lw=2); ax.plot(d.estimate, yy, "o", ms=7, color=BLUE, mec="white", mew=1.5)
        ax.set_yticks(yy, d.label); ax.tick_params(axis="y", length=0, colors=INK); ax.spines["left"].set_visible(False); ax.grid(axis="x", color="#ececec")
        ax.set_xlabel("Coefficient on AI(t-1), 95% CI" + ("  (per percentage point of data-center share)" if ai == "A5epri" else ""), color=MUTED)
        fig.tight_layout(); fig.savefig(f"{F}/{fn}.png", dpi=200); plt.close(fig)
    open(f"{base}/EXPORTS_README.md", "w").write(f"""# Exports for the PDF (prompt 11b, X15)

Built by `code/python/11b_exports.py {date}` from `tables/ff_analysis_panel_11b.csv`, `data/ff11b_iso.csv` and `tables/x12_leave_one_state_out.csv`. Missing values are blank; nothing is imputed.

## map_data.csv (51 rows: 50 states + DC)
| Column | Definition | Source |
|---|---|---|
| state, abbr | Name and USPS code | |
| census_region, census_division | Census Bureau regions and divisions | `fang_panel.csv`, build script division map |
| iso | ISO/RTO by the X15 capacity rule (EIA-860 2025): ISO with most operable nameplate if ISO share >= 50%; else SERC-other if SERC is the largest NERC region; else none | EIA-860 2025 (`2___Plant`, `3_1_Generator`) |
| ai_postings_2018, ai_postings_latest | AI job postings, 2018 and {LATEST} | Stanford AI Index (Burning Glass / Lightcast) |
| ai_postings_growth_pct | (latest / 2018 - 1) x 100 | |
| dc_jobs_per1000_2018, dc_jobs_per1000_latest | Private NAICS 518210 jobs per 1,000 workers; {LATEST} blank where BLS suppresses (AK, ND, SD, WY) | BLS QCEW |
| commercial_sales_growth_pct_2018_latest | Commercial retail electricity sales, % change 2018-{LATEST} | EIA-861 / state panel |
| epri_dc_share_2023 | Data centers' share of state electricity, 2023 (%); blank for AK, AR, DE, MS, VT, WV, DC (not in EPRI's table) | EPRI (2024) Table A1 |
| renew_share_2018, renew_share_latest | Renewable share of in-state utility-scale generation (0-1), 2018 and {LATEST} | EIA state generation file |
| wind_solar_gen_growth_pct, gas_gen_growth_pct | % change 2018-{LATEST}; blank if the 2018 base is 0 | EIA state generation file |
| battery_mw_latest | Operable battery MW (prime mover BA), {LATEST} | EIA-860 {LATEST} |
| rps_target_latest | LBNL current RPS/CES schedule, larger of RPS and CES (%), {LATEST} | LBNL (June 2026) |
| p1_beta_drop_state | P1 coefficient (A5, ALL-11b-noD6, wind + solar) with this state left out; blank for states not in that sample (AK, HI, DC) | `tables/x12_leave_one_state_out.csv` |

## national_trends.csv ({2015}-{LATEST})
Sums over the 51 areas. A total is blank in any year where a state is missing; `n_states_*` gives how many reported. AI postings start in 2018; data-center jobs are blank for {LATEST} (4 states suppressed).
""")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
