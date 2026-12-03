"""Presentation figures for the ECON 499R final report.

Reads only files already in the repo (results/, data/) and the small
Georgia generation extract in final_report/figure_data/. Every estimate drawn
here is copied from results/2026-12-02/finalize/paper_numbers.md (row numbers
noted next to each value). No new models are estimated.

Usage: python make_figures.py <repo_root> <out_dir>
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np
import pandas as pd

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# ---------- style ----------
fams = {f.name for f in font_manager.fontManager.ttflist}
FONT = "Fira Sans" if "Fira Sans" in fams else "DejaVu Sans"
plt.rcParams.update({
    "font.family": FONT, "font.size": 12, "axes.edgecolor": "#bdbdbd",
    "axes.labelcolor": "#444444", "xtick.color": "#555555", "ytick.color": "#555555",
    "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold",
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "axes.axisbelow": True,
})
TXT, TXT2, GRID, MUTED = "#191919", "#666666", "#e9e9e9", "#b8b8b8"
BLUE, GREEN, ORANGE, AQUA = "#257de0", "#008a17", "#f47230", "#00b894"
VIOLET, YELLOW, RED, DARK = "#6a4ce2", "#f2a600", "#dc3c3d", "#555555"
W, H, DPI = 13.33, 7.5, 150  # 16:9 slide


def frame(title, subtitle=None, source=None, figsize=(W, H)):
    fig = plt.figure(figsize=figsize)
    fig.text(0.04, 0.945, title, fontsize=21, fontweight="bold", color=TXT, va="top")
    if subtitle:
        fig.text(0.04, 0.875, subtitle, fontsize=13.5, color=TXT2, va="top")
    if source:
        import textwrap
        fig.text(0.04, 0.02, "\n".join(textwrap.wrap(source, 200)), fontsize=9.5, color=TXT2, va="bottom", linespacing=1.4)
    return fig


def left_label(fig, ax, y, text, x=0.04, **kw):
    from matplotlib.transforms import blended_transform_factory
    ax.text(x, y, text, transform=blended_transform_factory(fig.transFigure, ax.transData), va="center", clip_on=False, **kw)


def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI)
    plt.close(fig)
    print("wrote", name)


FF = ROOT / "results/2026-11-26/fang_focus"
panel = pd.read_csv(FF / "tables/ff_analysis_panel_11b.csv", low_memory=False)
mapd = pd.read_csv(FF / "map_data.csv")
nat = pd.read_csv(FF / "national_trends.csv")

# =====================================================================
# 01 Two booms: national series indexed to 2018 = 100
# =====================================================================
fig = frame("AI and renewables both boomed after 2018",
            "National totals, indexed so 2018 = 100. When everything rises together, the national trend alone can't show cause.",
            "Sources: Stanford AI Index / Lightcast (postings), BLS QCEW (data-center jobs, 2025 suppressed for 4 states), EIA (generation, sales). "
            "Battery capacity (×50.7) is off this scale.")
ax = fig.add_axes([0.07, 0.12, 0.70, 0.70])
base = nat.set_index("year").loc[2018]
series = [("ai_postings", "AI job postings", BLUE, 2.6),
          ("wind_solar_gen_mwh", "Wind + solar generation", GREEN, 2.6),
          ("dc_jobs", "Data-center jobs", MUTED, 1.8),
          ("gas_gen_mwh", "Gas generation", DARK, 1.8),
          ("commercial_sales_mwh", "Commercial electricity use", "#9a9a9a", 1.8)]
ends = []
for col, lab, c, lw in series:
    s = nat.set_index("year")[col].dropna()
    s = s[s.index >= 2018] / base[col] * 100
    ax.plot(s.index, s.values, color=c, lw=lw, marker="o", ms=4 if lw < 2 else 6)
    ends.append({"y": s.values[-1], "lab": lab, "c": c})
ends.sort(key=lambda e: e["y"])
for k, e in enumerate(ends):
    e["pos"] = e["y"] if k == 0 else max(e["y"], ends[k - 1]["pos"] + 24)
for e in ends:
    ax.text(2025.25, e["pos"], f"{e['lab']}  \u00d7{e['y']/100:.2f}", color=TXT if e["c"] in (BLUE, GREEN) else TXT2,
            fontsize=12.5, fontweight="bold" if e["c"] in (BLUE, GREEN) else "normal", va="center", clip_on=False)
ax.axhline(100, color="#cfcfcf", lw=1, ls="--")
ax.set_xlim(2017.7, 2025.3)
ax.set_ylim(0, 560)
ax.set_xticks(range(2018, 2026))
ax.grid(axis="y", color=GRID)
ax.set_ylabel("Index (2018 = 100)")
ax.axvline(2022.91, color="#9a9a9a", lw=1, ls=":")
ax.text(2022.96, 545, "ChatGPT launch (Nov 2022)", fontsize=11, color=TXT2, va="top")
save(fig, "01_two_booms.png")

# =====================================================================
# 02 Tile maps: where data-center power is vs where wind+solar grew
# =====================================================================
TILES = {"AK": (0, 0), "ME": (11, 0), "WI": (6, 1), "VT": (10, 1), "NH": (11, 1),
         "WA": (1, 2), "ID": (2, 2), "MT": (3, 2), "ND": (4, 2), "MN": (5, 2), "IL": (6, 2), "MI": (7, 2), "NY": (9, 2), "MA": (10, 2),
         "OR": (1, 3), "NV": (2, 3), "WY": (3, 3), "SD": (4, 3), "IA": (5, 3), "IN": (6, 3), "OH": (7, 3), "PA": (8, 3), "NJ": (9, 3), "CT": (10, 3), "RI": (11, 3),
         "CA": (1, 4), "UT": (2, 4), "CO": (3, 4), "NE": (4, 4), "MO": (5, 4), "KY": (6, 4), "WV": (7, 4), "VA": (8, 4), "MD": (9, 4), "DE": (10, 4),
         "AZ": (2, 5), "NM": (3, 5), "KS": (4, 5), "AR": (5, 5), "TN": (6, 5), "NC": (7, 5), "SC": (8, 5), "DC": (9, 5),
         "OK": (4, 6), "LA": (5, 6), "MS": (6, 6), "AL": (7, 6), "GA": (8, 6),
         "HI": (0, 7), "TX": (4, 7), "FL": (9, 7)}
assert len(TILES) == 51

panel["ws_share"] = (panel.gen_wind_mwh + panel.gen_solar_mwh) / panel.gen_total_mwh * 100
wsw = panel.pivot(index="state", columns="year", values="ws_share")
ws_gain = (wsw[2025] - wsw[2018])
mp = mapd.set_index("abbr")
mp["ws_gain"] = ws_gain
mp["ws2018"] = wsw[2018]


def tile_map(ax, values, cmap, vmin, vmax, fmt, highlight=("VA", "GA", "TX")):
    cm = plt.get_cmap(cmap)
    for st, (c, r) in TILES.items():
        v = values.get(st, np.nan)
        if pd.isna(v):
            fc, tc = "#f1f1f1", "#9a9a9a"
        else:
            t = (min(max(v, vmin), vmax) - vmin) / (vmax - vmin)
            fc = cm(0.12 + 0.88 * t)
            tc = "white" if t > 0.55 else TXT
        ec = TXT if st in highlight else "white"
        lw = 2.2 if st in highlight else 1.5
        ax.add_patch(FancyBboxPatch((c + 0.05, -r + 0.05), 0.9, 0.9, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=fc, ec=ec, lw=lw))
        ax.text(c + 0.5, -r + 0.62, st, ha="center", va="center", fontsize=10.5, fontweight="bold", color=tc)
        ax.text(c + 0.5, -r + 0.3, "–" if pd.isna(v) else fmt(v), ha="center", va="center", fontsize=8.5, color=tc)
    ax.set_xlim(-0.2, 12.2)
    ax.set_ylim(-7.3, 1.2)
    ax.set_aspect("equal")
    ax.axis("off")


fig = frame("Data-center power is concentrated in a few states; wind and solar grew most in windy, sunny ones",
            "Left: data centers' share of each state's electricity, 2023. Right: gain in wind + solar share of in-state generation, 2018–2025.",
            "Sources: EPRI (2024) Table A1 (blank: state not in EPRI's table); EIA net generation by state. Outlined: VA, GA, TX. Descriptive maps, not a test.")
ax1 = fig.add_axes([0.02, 0.08, 0.47, 0.72])
tile_map(ax1, mp["epri_dc_share_2023"].to_dict(), "Blues", 0, 15, lambda v: f"{v:.0f}%")
ax1.text(6, 1.05, "Data-center share of electricity, 2023", ha="center", fontsize=14, fontweight="bold", color=BLUE)
ax2 = fig.add_axes([0.51, 0.08, 0.47, 0.72])
tile_map(ax2, mp["ws_gain"].to_dict(), "Greens", 0, 25, lambda v: f"+{v:.0f}" if v >= 0 else f"{v:.0f}")
ax2.text(6, 1.05, "Wind + solar share gain, 2018–2025 (points)", ha="center", fontsize=14, fontweight="bold", color=GREEN)
save(fig, "02_maps_dc_power_vs_wind_solar.png")

# =====================================================================
# 03 Scatter: DC share 2023 vs wind+solar gain (descriptive)
# =====================================================================
sc = mp[["epri_dc_share_2023", "ws_gain", "ws2018"]].dropna()
fig = frame("The biggest data-center state added little wind and solar",
            "Each dot is a state. Windy plains states host data centers and kept building wind; Virginia, at 25.6%, gained under 8 points.",
            "Sources: EPRI (2024) Table A1; EIA net generation by state. 44 states with EPRI values. Descriptive only, not a regression: "
            "where states start (wind and sun resources) predicts their gains far better.")
ax = fig.add_axes([0.08, 0.13, 0.86, 0.68])
ax.scatter(sc.epri_dc_share_2023, sc.ws_gain, s=70, color=MUTED, edgecolor="white", lw=1.2, zorder=3)
for st, (dx, dy, c) in {"VA": (-0.4, 1.4, BLUE), "GA": (0.4, -2.2, BLUE), "TX": (0.4, 0.9, TXT2), "IA": (0.4, 0.9, TXT2),
                        "ND": (0.4, 0.9, TXT2), "NE": (0.4, -2.0, TXT2), "OR": (0.4, -2.0, TXT2), "WY": (-1.2, 1.2, TXT2),
                        "SD": (0.4, 0.4, TXT2), "NM": (0.4, 0.4, TXT2)}.items():
    x, y = sc.loc[st, "epri_dc_share_2023"], sc.loc[st, "ws_gain"]
    if c == BLUE:
        ax.scatter([x], [y], s=110, color=BLUE, edgecolor="white", lw=1.5, zorder=4)
    ax.text(x + dx, y + dy, st, fontsize=12, fontweight="bold" if c == BLUE else "normal", color=c)
ax.set_xlabel("Data centers' share of state electricity, 2023 (%)")
ax.set_ylabel("Wind + solar share gain, 2018–2025 (percentage points)")
ax.grid(color=GRID)
ax.set_xlim(-0.5, 27.5)
ax.axhline(0, color="#cfcfcf", lw=1)
save(fig, "03_scatter_dc_power_vs_wind_solar_gain.png")

# =====================================================================
# 04 Fang ladder (paper_numbers rows 13, 145, 150, 20, 14; 145/150 = rows 16/17 with their CIs)
# =====================================================================
ladder = [
    ("Fang et al. (2025), as published\n2018–2021, older EIA data", 0.0531, None, None, "p < 0.01"),
    ("Our rerun: same model, same EIA release\n(June 2023 SEDS)", 0.0348, -0.0011, 0.0706, "p 0.057"),
    ("Same model, current EIA data\n(after the 2023 accounting change)", -0.0188, -0.0558, 0.0182, "p 0.317"),
    ("Same model, longer window\n2018–2024", -0.0252, -0.0502, -0.0002, "p 0.048, fails timing test"),
    ("Our design: year effects, AI a year earlier,\nstate-clustered errors, 2019–2024", -0.0479, -0.1068, 0.0110, "p 0.109"),
]
fig = frame("Fang et al.'s positive result fades with current data or a longer window",
            "Estimated effect of AI job postings on total renewable energy use. Dots = estimate; bars = 95% confidence interval.",
            "Sources: Fang, Lee & Li (2025) Table 2 col. 6; our estimates, paper_numbers.md rows 13, 145, 150, 20, 14. "
            "N = 204 (rows 1–3), 357 (row 4), 300 (row 5). Fang et al. report no interval.")
ax = fig.add_axes([0.36, 0.13, 0.60, 0.68])
ys = np.arange(len(ladder))[::-1]
for y, (lab, b, lo, hi, note) in zip(ys, ladder):
    c = BLUE if y == ys[0] else (TXT if y == ys[-1] else "#7a7a7a")
    if lo is not None:
        ax.plot([lo, hi], [y, y], color=c, lw=3, solid_capstyle="round", alpha=0.9)
    ax.scatter([b], [y], s=150, color=c, zorder=3, edgecolor="white", lw=1.5)
    ax.text(0.125, y, f"{b:+.3f}".replace("-", "−") + f"   {note}", va="center", fontsize=11.5, color=TXT2)
    left_label(fig, ax, y, lab, fontsize=12, color=TXT, fontweight="bold" if y in (ys[0], ys[-1]) else "normal")
ax.axvline(0, color=DARK, lw=1.2)
ax.axvline(0.0531, color=BLUE, lw=1, ls=":")
ax.text(0.0531, len(ladder) - 0.45, "Fang et al.", color=BLUE, fontsize=10.5, ha="center")
ax.text(0, len(ladder) - 0.45, "no effect", color=DARK, fontsize=10.5, ha="center")
ax.set_xlim(-0.12, 0.25)
ax.set_ylim(-0.6, len(ladder) - 0.3)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_xticks([-0.10, -0.05, 0, 0.05, 0.10])
ax.set_xlabel("Effect on renewable use (0.05 = a 10% rise in AI postings goes with a 0.5% rise in renewables)")
ax.grid(axis="x", color=GRID)
save(fig, "04_fang_replication_ladder.png")

# =====================================================================
# 05 SEDS accounting change
# =====================================================================
seds = pd.read_csv(ROOT / "data/seds_old_basis.csv")
hr = seds.groupby("year").hr_kbtu_kwh.first()
s21 = seds[seds.year == 2021].copy()
s21["shrink"] = (1 - s21.re_bbtu_current / s21.re_bbtu_rebuilt) * 100
s21 = s21.sort_values("shrink").reset_index(drop=True)
fig = frame("Why Fang et al.'s number moved: EIA changed how it counts wind, solar and hydro",
            "In 2023 EIA began crediting each kWh at 3,412 Btu instead of a fossil-plant heat rate. States with more wind, solar and hydro shrank more.",
            "Sources: EIA SEDS change notice (Oct 2023); our rebuild of the old basis (data/seds_old_basis.csv), 2021. "
            "Biomass and biofuels were not affected. Of the drop from +0.035 to −0.019, about 61% comes from this change, 39% from later revisions.")
ax = fig.add_axes([0.06, 0.17, 0.30, 0.62])
yrs = list(range(2015, 2022))
ax.bar(range(len(yrs)), [hr[y] * 1000 for y in yrs], color=MUTED, width=0.7)
ax.bar(len(yrs) + 0.6, 3412, color=BLUE, width=0.9)
ax.set_xticks(list(range(len(yrs))) + [len(yrs) + 0.6])
ax.set_xticklabels([str(y)[2:] for y in yrs] + ["New\nrule"], fontsize=11)
ax.set_ylabel("Btu credited per kWh of wind, solar or hydro")
ax.set_ylim(0, 10500)
ax.grid(axis="y", color=GRID)
ax.text(3, 9700, "Old rule: 8,767–9,314", ha="center", fontsize=12, color=TXT2)
ax.text(len(yrs) + 0.6, 3700, "3,412", ha="center", fontsize=13, fontweight="bold", color=BLUE)
ax.set_title("Each kWh now counts ~62% less", loc="left", fontsize=13.5, color=TXT)
ax2 = fig.add_axes([0.45, 0.17, 0.52, 0.62])
cols = [BLUE if st in ("GA", "VA") else MUTED for st in s21.state]
ax2.bar(range(len(s21)), s21.shrink, color=cols, width=0.8)
for st in ["MS", "GA", "VA", "IA", "CA", "TX", "WA", "WY"]:
    i = s21.index[s21.state == st][0]
    ax2.text(i, s21.shrink[i] + 1.2, st, ha="center", fontsize=10, color=BLUE if st in ("GA", "VA") else TXT2,
             fontweight="bold" if st in ("GA", "VA") else "normal")
ax2.set_xticks([])
ax2.set_ylabel("Drop in the state's total renewables, 2021 (%)")
ax2.set_ylim(0, 65)
ax2.grid(axis="y", color=GRID)
ax2.set_title("So each state's series shrank by a different amount (3% to 58%)", loc="left", fontsize=13.5, color=TXT)
save(fig, "05_seds_accounting_change.png")

# =====================================================================
# 06 Results scorecard (paper_numbers rows noted)
# =====================================================================
rows = [
    # label, outcome, est, lo, hi, N, sig?, timing, row
    ("Data-center jobs", "Renewable share of generation", -0.0101, -0.0223, 0.0020, "550 (50)", "No", "Fails", "1, 4–6"),
    ("Data-center jobs", "Total renewable use", -0.0567, -0.1460, 0.0325, "500 (50)", "No", "—", "15"),
    ("AI job postings", "Total renewable use", -0.0479, -0.1068, 0.0110, "300 (50)", "No", "—", "14"),
    ("AI job postings, all controls", "Total renewable use", -0.0903, -0.1598, -0.0209, "192 (32)", "Yes (q 0.037)", "Fails", "120–121"),
    ("AI power index", "Wind + solar generation", 0.0122, -0.2296, 0.2540, "204 (33)", "No (q 0.92)", "Passes", "52, 54–55"),
    ("AI power index", "Total renewable use", 0.0115, -0.0477, 0.0706, "204 (33)", "No (q 0.92)", "Passes", "57, 59–60"),
    ("AI power index", "Gas generation", 0.0158, -0.0803, 0.1119, "204 (33)", "No (q 0.92)", "Passes", "62, 64–65"),
    ("EPRI data-center share × after 2022", "Wind + solar generation", 0.0096, -0.0154, 0.0345, "221 (32)", "No (q 0.54)", "Fails", "108, 110"),
    ("EPRI data-center share × after 2022", "Total renewable use", 0.0024, -0.0055, 0.0104, "221 (32)", "No (q 0.54)", "Fails", "112, 114"),
    ("EPRI data-center share × after 2022", "Gas generation", -0.0058, -0.0183, 0.0067, "221 (32)", "No (q 0.54)", "Fails", "116, 118"),
]
fig = frame("No AI measure passes both checks",
            "Each row is one main test. A bar crossing the dashed line means we can't tell the effect from zero. Each row has its own scale.",
            "All rows: state and year effects, AI one year earlier, errors clustered by state. N = state-years (states). "
            "Rows from paper_numbers.md (last column). “Timing” = lead test; — = not run for that row.")
top, rowh = 0.79, 0.066
hdr_y = top + 0.012
for x, t in [(0.04, "AI measure"), (0.245, "Outcome"), (0.425, "Estimate and 95% interval"), (0.70, "N"),
             (0.765, "Significant?"), (0.865, "Timing"), (0.925, "Rows")]:
    fig.text(x, hdr_y, t, fontsize=11.5, fontweight="bold", color=TXT2)
for i, (m, o, b, lo, hi, n, sig, tim, r) in enumerate(rows):
    y = top - (i + 0.5) * rowh
    if i % 2 == 0:
        fig.patches.append(Rectangle((0.03, y - rowh / 2), 0.95, rowh, transform=fig.transFigure, color="#f6f6f6", zorder=-10))
    fig.text(0.04, y, m, fontsize=11.5, va="center", color=TXT)
    fig.text(0.245, y, o, fontsize=11.5, va="center", color=TXT)
    ax = fig.add_axes([0.425, y - rowh * 0.35, 0.20, rowh * 0.7])
    span = max(abs(lo), abs(hi)) * 1.15
    crosses = lo < 0 < hi
    c = MUTED if crosses else ORANGE
    ax.plot([lo, hi], [0, 0], color=c, lw=5, solid_capstyle="round")
    ax.scatter([b], [0], s=60, color=TXT, zorder=3)
    ax.axvline(0, color=DARK, lw=1, ls="--")
    ax.set_xlim(-span, span)
    ax.set_ylim(-1, 1)
    ax.axis("off")
    fig.text(0.632, y, f"{b:+.3f}".replace("-", "−"), fontsize=11, va="center", color=TXT2)
    fig.text(0.70, y, n, fontsize=11, va="center", color=TXT2)
    fig.text(0.765, y, sig, fontsize=11, va="center", color=ORANGE if sig.startswith("Yes") else TXT2,
             fontweight="bold" if sig.startswith("Yes") else "normal")
    fig.text(0.865, y, tim, fontsize=11, va="center", color=RED if tim == "Fails" and sig.startswith("Yes") else TXT2,
             fontweight="bold" if tim == "Fails" and sig.startswith("Yes") else "normal")
    fig.text(0.925, y, r, fontsize=9.5, va="center", color=TXT2)
save(fig, "06_results_scorecard.png")

# =====================================================================
# 07 Lead test schematic
# =====================================================================
fig = frame("The timing test: the future can't cause the past",
            "If next year's AI “predicts” this year's renewables as well as last year's AI does, the link is about which states were already on that path.",
            "Our rule: a finding needs the lead (future AI) to be less than half the lag (past AI) and not significant. "
            "Example from our data: renewable share, past AI +0.002 (p 0.83) vs future AI −0.021 (p 0.007).")
ax = fig.add_axes([0.04, 0.10, 0.92, 0.70])
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis("off")
for x, lab in [(1.5, "Last year\n(t − 1)"), (5, "This year\n(t)"), (8.5, "Next year\n(t + 1)")]:
    ax.text(x, 5.45, lab, ha="center", va="center", fontsize=14, color=TXT2)
    ax.plot([x, x], [0.4, 4.9], color=GRID, lw=1.2, zorder=0)
box = dict(boxstyle="round,pad=0.5", lw=0)
ax.text(1.5, 3.6, "AI grows", ha="center", va="center", fontsize=15, fontweight="bold", color="white", bbox={**box, "fc": BLUE})
ax.text(5, 2.4, "Renewables\ngrow", ha="center", va="center", fontsize=15, fontweight="bold", color="white", bbox={**box, "fc": GREEN})
ax.text(8.5, 3.6, "AI grows", ha="center", va="center", fontsize=15, fontweight="bold", color="white", bbox={**box, "fc": "#8fb9ea"})
ax.annotate("", xy=(4.1, 2.75), xytext=(2.4, 3.4), arrowprops=dict(arrowstyle="-|>", lw=3, color=TXT))
ax.text(3.0, 4.15, "Possible cause\n(the “lag”)", ha="center", fontsize=13, color=TXT)
ax.annotate("", xy=(5.9, 2.75), xytext=(7.6, 3.4), arrowprops=dict(arrowstyle="-|>", lw=3, color=RED, ls="--"))
ax.text(7.0, 4.15, "Impossible as a cause\n(the “lead”)", ha="center", fontsize=13, color=RED)
ax.text(5, 0.75, "Lead as strong as the lag → selection or a shared trend, not AI.\nIn our data the lead is about as large as the lag almost everywhere.",
        ha="center", va="center", fontsize=13.5, color=TXT,
        bbox=dict(boxstyle="round,pad=0.6", fc="#f4f4f4", ec="none"))
save(fig, "07_timing_test_explained.png")

# =====================================================================
# 08 Timeline: why 2015-2024 is probably too early
# =====================================================================
fig = frame("Timing: renewables triggered by the AI boom would mostly arrive after our data end",
            "If AI demand prompted a new solar or wind project in 2023, typical lead times put it online around 2028.",
            "Sources: ChatGPT launch Nov 30, 2022; Epoch AI (large AI data centers: ~1 to 3.6 years from construction to operation); "
            "LBNL Queued Up 2026 (median request-to-operation over 5 years for projects built in 2025); Deschenes, Malloy & McDonald (2023) (most RPS-driven capacity ~5 years after adoption).")
ax = fig.add_axes([0.25, 0.14, 0.72, 0.64])
x0, x1 = 2015, 2031
lanes = [
    ("Our data (outcomes)", 2015, 2025.99, MUTED, "2015–2025"),
    ("AI build-out era", 2022.91, 2031, BLUE, "from late 2022"),
    ("Build a large AI data center", 2023, 2025.5, "#8fb9ea", "~1–3.6 yrs"),
    ("Get a new renewable plant connected", 2023, 2028.2, GREEN, "median > 5 yrs"),
    ("Known policy effect (RPS) shows up", 2023, 2028, "#7fc48b", "~5 yrs"),
]
for i, (lab, a, b, c, note) in enumerate(lanes):
    y = len(lanes) - 1 - i
    ax.barh(y, b - a, left=a, height=0.55, color=c, edgecolor="none")
    ax.text(a + 0.1, y, note, va="center", fontsize=11.5, color="white" if c not in (MUTED, "#8fb9ea", "#7fc48b") else TXT)
    left_label(fig, ax, y, lab, fontsize=12.5, color=TXT)
ax.axvline(2026, color=DARK, lw=1.5, ls="--")
ax.text(2026.1, len(lanes) - 0.35, "data end", fontsize=11, color=DARK)
ax.set_xlim(x0, x1)
ax.set_ylim(-0.6, len(lanes) - 0.2)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_xticks(range(2015, 2032, 2))
ax.grid(axis="x", color=GRID)
save(fig, "08_timeline_too_early.png")

# =====================================================================
# 09 Georgia generation mix 2015 vs 2025
# =====================================================================
ga = pd.read_csv(ROOT / "final_report/figure_data/georgia_generation_by_source_2015_2025.csv").set_index("year")
groups = {"Natural gas": ["Natural Gas"], "Nuclear": ["Nuclear"], "Coal": ["Coal"],
          "Solar": ["Solar Thermal and Photovoltaic"], "Biomass": ["Wood and Wood Derived Fuels", "Other Biomass"],
          "Hydro": ["Hydroelectric Conventional"]}
gcol = {"Natural gas": ORANGE, "Nuclear": VIOLET, "Coal": DARK, "Solar": GREEN, "Biomass": "#7fc48b", "Hydro": AQUA}
share = pd.DataFrame({k: ga[v].sum(axis=1) / ga["Total"] * 100 for k, v in groups.items()})
fig = frame("Georgia: solar rose from 0.1% to 7.7% of generation, but gas and nuclear still dominate",
            "Share of Georgia's in-state electricity generation by source. Georgia has no utility-scale wind.",
            "Source: EIA net generation by state, total electric power industry, 2015 and 2025. Oil, other gases and pumped storage (<1% combined) not shown.")
ax = fig.add_axes([0.10, 0.16, 0.76, 0.60])
for j, yr in enumerate([2025, 2015]):
    left = 0
    for k in groups:
        v = share.loc[yr, k]
        ax.barh(j, v, left=left, color=gcol[k], height=0.6, edgecolor="white", lw=2)
        if v >= 5:
            ax.text(left + v / 2, j, f"{k}\n{v:.1f}%", ha="center", va="center", fontsize=11.5, color="white", fontweight="bold")
        left += v
    small = [f"{k} {share.loc[yr, k]:.1f}%" for k in ["Solar", "Biomass", "Hydro"] if share.loc[yr, k] < 5]
    ax.text(101.5, j, "\n".join(small), va="center", fontsize=11.5, color=TXT2, clip_on=False)
ax.set_yticks([0, 1])
ax.set_yticklabels(["2025", "2015"], fontsize=15, fontweight="bold")
ax.set_xlim(0, 100)
ax.set_xticks([0, 20, 40, 60, 80, 100])
ax.set_xlabel("% of in-state generation")
s15, s25 = share.loc[2015, "Solar"], share.loc[2025, "Solar"]
pass
ax.spines["left"].set_visible(False)
save(fig, "09_georgia_generation_mix.png")

# =====================================================================
# 10 Georgia demand: data-center jobs and Georgia Power large load
# =====================================================================
gpan = panel[panel.state == "GA"].set_index("year")
ll = pd.read_csv(ROOT / "data/georgia_large_load_table2.csv").set_index("row")
fig = frame("Georgia's data-center demand is real and mostly still ahead",
            "Left: data-center jobs per 1,000 workers (Georgia rose from 22nd to 3rd). Right: Georgia Power's large-load pipeline and signed commitments.",
            "Sources: BLS QCEW industry 518210 (2015–2024); Georgia Power Large Load Economic Development Report Q2 2026, Table 2 (PSC Docket 55378), "
            "load scheduled through the mid-2030s. 2024 quarterly reports not obtained.")
ax = fig.add_axes([0.07, 0.14, 0.38, 0.62])
s = gpan.loc[2015:2024, "ai_dc_per1000"]
ax.plot(s.index, s.values, color=BLUE, lw=2.8, marker="o", ms=6)
ax.text(2015, s[2015] + 0.25, f"{s[2015]:.2f}", ha="center", color=TXT, fontsize=12)
ax.text(2024, s[2024] + 0.25, f"{s[2024]:.2f}", ha="center", color=TXT, fontsize=12, fontweight="bold")
ax.set_ylim(0, 6.2)
ax.set_xticks(range(2015, 2025, 3))
ax.grid(axis="y", color=GRID)
ax.set_ylabel("Data-center jobs per 1,000 workers")
ax2 = fig.add_axes([0.55, 0.14, 0.42, 0.62])
labs = ["Oct 2023\nIRP update", "Q1 2026", "Q2 2026"]
pipe = [ll.loc["Total pipeline", c] for c in ["ifiling_mid2030s", "q1_2026_mid2030s", "q2_2026_mid2030s"]]
com = [ll.loc["Commitments", c] for c in ["ifiling_mid2030s", "q1_2026_mid2030s", "q2_2026_mid2030s"]]
xx = np.arange(3)
ax2.bar(xx - 0.2, np.array(pipe) / 1000, width=0.38, color=MUTED, label="Pipeline (incl. prospects)")
ax2.bar(xx + 0.2, np.array(com) / 1000, width=0.38, color=BLUE, label="Signed commitments")
for x, p, c in zip(xx, pipe, com):
    ax2.text(x - 0.2, p / 1000 + 1.5, f"{p/1000:.1f}", ha="center", fontsize=11.5, color=TXT2)
    ax2.text(x + 0.2, c / 1000 + 1.5, f"{c/1000:.1f}", ha="center", fontsize=11.5, color=TXT, fontweight="bold")
ax2.set_xticks(xx)
ax2.set_xticklabels(labs, fontsize=11.5)
ax2.set_ylabel("Gigawatts (GW)")
ax2.set_ylim(0, 95)
ax2.grid(axis="y", color=GRID)
ax2.legend(frameon=False, loc="upper left", fontsize=11.5)
save(fig, "10_georgia_demand.png")

# =====================================================================
# 11 Georgia attribution (part3_reporting: ga_* tags)
# =====================================================================
actual = 0.0758 * 100
lo_, hi_ = -0.0186 * 100, 0.0183 * 100
fig = frame("In Georgia, AI explains at most about a quarter of solar's rise, and likely much less",
            "Rise in Georgia's solar share vs. the range our model allows AI to explain (most AI-favorable end of the 95% interval).",
            "Inputs: data-center jobs rose 3.07 per 1,000 workers (lagged); coefficient 95% CI −0.0061 to +0.0059 per job per 1,000; "
            "implied −1.9 to +1.8 points vs actual +7.6. 1.83 / 7.58 ≈ 25%. The point estimate has the opposite sign. Source: part3_reporting.csv.")
ax = fig.add_axes([0.30, 0.18, 0.64, 0.56])
ax.barh(1, actual, color=GREEN, height=0.5)
ax.text(actual + 0.15, 1, f"+{actual:.1f} points", va="center", fontsize=14, fontweight="bold", color=TXT)
ax.plot([lo_, hi_], [0, 0], color=BLUE, lw=10, solid_capstyle="butt", alpha=0.85)
ax.scatter([0], [0], color=TXT, s=60, zorder=3)
ax.text(hi_ + 0.2, 0, f"{lo_:+.1f} to {hi_:+.1f} points".replace("-", "−"), va="center", fontsize=14, fontweight="bold", color=BLUE)
ax.axvline(0, color=DARK, lw=1)
ax.set_yticks([])
ax.set_xlim(-2.5, 9.5)
ax.set_ylim(-0.6, 1.6)
ax.spines["left"].set_visible(False)
ax.set_xlabel("Percentage points of Georgia's generation")
left_label(fig, ax, 1, "Actual solar share rise,\n2015 \u2192 2025", fontsize=13, color=TXT)
left_label(fig, ax, 0, "Part AI could explain\n(95% range)", fontsize=13, color=TXT)
ax.grid(axis="x", color=GRID)
save(fig, "11_georgia_attribution.png")

# =====================================================================
# 12 Solar cost projection (Wright's law)
# =====================================================================
pl = pd.read_csv(ROOT / "results/2026-11-04/georgia_solar/projection_long.csv")
fig = frame("Solar keeps getting cheaper: about \\$37/MWh by 2035 in our central case",
            "Projected utility-scale solar cost with a 24% learning rate (each doubling of global capacity cuts cost 24%).",
            "Sources: LBNL utility-scale solar cost (base); IEA WEO 2025 Annex A capacity paths (2035 global PV: 6,960 / 7,639 / 10,783 GW). "
            "Shaded band: all 12 combinations (4 learning rates × 3 paths). 2025 dollars.")
ax = fig.add_axes([0.08, 0.13, 0.74, 0.66])
band = pl.groupby("year").lcoe_2025usd_mwh.agg(["min", "max"])
ax.fill_between(band.index, band["min"], band["max"], color="#e6f1e8", lw=0)
for path, c, lw in [("Low", "#7fc48b", 1.8), ("Central", GREEN, 3), ("High", "#005e10", 1.8)]:
    s = pl[(pl.lr_label == "24% (main)") & (pl.path == path)].set_index("year").lcoe_2025usd_mwh
    ax.plot(s.index, s.values, color=c, lw=lw)
    ax.text(2035.15, s[2035] + {"Low": 1.6, "Central": -0.6, "High": -1.0}[path], f"{path} capacity: \\${s[2035]:.0f}", va="center", fontsize=11.5,
            color=TXT if path == "Central" else TXT2, fontweight="bold" if path == "Central" else "normal")
ax.set_xlim(2025, 2035)
ax.set_ylim(0, 70)
ax.set_ylabel("\\$ per MWh (2025 dollars)")
ax.grid(axis="y", color=GRID)
ax.text(2025.2, 66, f"All 12 combinations in 2035: \\${band.loc[2035, 'min']:.0f}\u2013\\${band.loc[2035, 'max']:.0f}",
        fontsize=11.5, color=TXT2)
save(fig, "12_solar_cost_2035.png")

# =====================================================================
# 13 Proxy map: which AI measures could work (2x2)
# =====================================================================
fig = frame("The AI-measure problem: nothing both tracks data-center power and changes every year",
            "Where each candidate AI measure sits. A good measure for this question belongs in the top-right box.",
            "Positions are qualitative. Numbers in brackets: rank correlation with EPRI's 2023 data-center MWh (paper_numbers.md rows 32, 35, 46). "
            "Usage data (Anthropic, search trends) shows where AI is used, not where it is computed.")
ax = fig.add_axes([0.16, 0.15, 0.80, 0.66])
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.add_patch(Rectangle((5, 5), 5, 5, color="#eaf3fd", zorder=0))
ax.axvline(5, color="#d0d0d0", lw=1)
ax.axhline(5, color="#d0d0d0", lw=1)
ax.text(9.85, 9.7, "What we need", ha="right", va="top", fontsize=13, fontweight="bold", color=BLUE)
ax.set_xticks([2.5, 7.5])
ax.set_xticklabels(["One snapshot or national only", "Changes by state every year"], fontsize=12.5)
ax.set_yticks([2.5, 7.5])
ax.set_yticklabels(["Weak link to\ndata-center power", "Strong link to\ndata-center power"], fontsize=12.5)
ax.tick_params(length=0)
for s_ in ax.spines.values():
    s_.set_visible(False)
pts = [
    (7.6, 3.9, "Data-center jobs [0.62]", "used", "Used: all hosting, not AI power"),
    (5.6, 2.6, "AI job postings [0.51]", "used", "Used: talent, not power"),
    (7.6, 1.2, "AI power index [0.16]", "used", "Used: really commercial load"),
    (2.6, 8.4, "EPRI data-center share, 2023", "used", "Used: one year only"),
    (2.0, 6.2, "LBNL national data-center TWh", "cand", "Nation only"),
    (2.2, 3.2, "Anthropic / search usage", "cand", "Where AI is used, not computed"),
    (5.6, 8.6, "Company-disclosed site electricity", "best", "Meta reports MWh per campus per year"),
    (7.9, 7.1, "Epoch AI campus tracker", "cand", "Large AI sites; mostly 2024 on"),
    (5.6, 5.8, "Utility large-load filings", "cand", "Few states, mostly forecasts"),
]
for x, y, lab, kind, note in pts:
    c = {"used": MUTED, "cand": "#8fb9ea", "best": BLUE}[kind]
    ax.scatter([x], [y], s=220 if kind == "best" else 150, color=c, edgecolor="white", lw=1.5, zorder=3)
    ax.text(x + 0.25, y + 0.12, lab, fontsize=12, fontweight="bold" if kind == "best" else "normal", color=TXT, va="bottom")
    ax.text(x + 0.25, y - 0.08, note, fontsize=10.5, color=TXT2, va="top")
ax.scatter([], [], s=120, color=MUTED, label="Used in this project")
ax.scatter([], [], s=120, color="#8fb9ea", label="Candidate, not used")
ax.scatter([], [], s=120, color=BLUE, label="Best single next step")
ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0.0, 0.0), ncol=1, fontsize=11.5)
save(fig, "13_ai_measure_problem.png")

# =====================================================================
# 14 Why no effect: ranked explanations
# =====================================================================
fig = frame("Why we see no effect: three explanations, ranked",
            "How likely each explanation is, given what our checks showed.",
            "Based on: lead test results (rows 4–6, 23, 121), placebos (19, 96–97), RPS positive control (124–126), validation (32–48), "
            "and agreement across TWFE, first differences, state trends, DML and division-level models (93–103).")
ax = fig.add_axes([0.04, 0.10, 0.92, 0.72])
ax.set_xlim(0, 10)
ax.set_ylim(-0.3, 8.7)
ax.axis("off")
items = [
    ("1  Timing and design", "Most likely", 3,
     "AI's power build-out began in late 2022; new renewables take 5+ years to connect.\n"
     "Future AI “predicts” renewables as well as past AI (selection). Placebos “work”.\n"
     "Our design doesn't recover the known delayed effect of state renewable mandates either."),
    ("2  The AI measure", "Likely", 2,
     "No measure both tracks data-center power and changes every year.\n"
     "Data-center jobs don't even predict commercial electricity use (−0.00372, p 0.764).\n"
     "Clean-power contracts cross state lines, so in-state renewables may miss AI's purchases."),
    ("3  The statistical model", "Least likely", 1,
     "Fixed effects, first differences, state trends, divisions, spatial models and machine\n"
     "learning (DML) agree; one post-hoc DML signal was not confirmed by regular regression.\n"
     "A fancier model can't fix a measure or a window that misses the effect."),
]
for i, (h, lik, dots, body) in enumerate(items):
    y = 8.0 - i * 2.95
    ax.add_patch(FancyBboxPatch((0.05, y - 2.15), 9.9, 2.55, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="#f6f6f6" if i else "#eaf3fd", ec="none"))
    ax.text(0.35, y, h, fontsize=17, fontweight="bold", color=TXT, va="center")
    for d in range(3):
        ax.scatter([7.9 + d * 0.35], [y], s=170, color=BLUE if d < dots else "#d6d6d6", zorder=3)
    ax.text(9.0, y, lik, fontsize=13.5, color=BLUE if dots == 3 else TXT2, va="center", fontweight="bold" if dots == 3 else "normal")
    ax.text(0.35, y - 0.4, body, fontsize=12.5, color=TXT2, va="top", linespacing=1.45)
save(fig, "14_why_no_effect_ranked.png")

print("done")
