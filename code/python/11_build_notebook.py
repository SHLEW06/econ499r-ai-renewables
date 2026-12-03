#!/usr/bin/env python3
"""Builds notebooks/11_fang_focus.ipynb (09 style: Question / What we ran / tables and figures / Reading) and executes it.

Usage: python3 code/python/11_build_notebook.py <date YYYY-MM-DD> [date_11b YYYY-MM-DD]
With date_11b, an 11b section (EXPERIMENTS 15.10) is added from results/<date_11b>/fang_focus/ and the 11b part of the summary.
The Readings are written from the result files of the same date (results/<date>/fang_focus/); rerunning the models
without updating the Readings here would leave them stale, so the builder asserts the headline numbers first.
"""
import sys, subprocess
import pandas as pd, nbformat as nbf


def check(date):
    T = f"results/{date}/fang_focus/tables/"
    r = pd.read_csv(T + "ff_results.csv")
    p = r[(r.block == "E") & (r.ai == "A7power") & r.spec.str.match(r"P[123]-a-all$")].set_index("spec")
    assert round(p.loc["P1-a-all", "qval"], 2) == 0.92 and round(p.loc["P2-a-all", "estimate"], 4) == 0.0115, "Readings are stale: update 11_build_notebook.py"
    s0 = pd.read_csv(T + "step0_checks.csv"); assert s0.match.all()


def build(date):
    T = f"../results/{date}/fang_focus/tables/"; F = f"../results/{date}/fang_focus/figures/"
    md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
    c = []
    c.append(md(f"""# Prompt 11: Fang-focused retest

**Status:** run {date}. Drivers: `code/R/11a_step0.R`, `code/R/11b_fang_focus.R`, `code/python/11_dml.py`, `code/python/11_fang_focus_tables.py`; data `econ499r_starter/scripts/build_fang_focus_tables.py` -> `data/ff_panel.csv`. Results: `results/{date}/fang_focus/`. Every model was pre-registered in `EXPERIMENTS.md` section 15 before it ran (commits e406075 and eacb4e5). Deviations X6-X9 were logged during the run; X7-X9 came after seeing results and are labelled post hoc. Summary: `results/{date}/fang_focus/11_summary.md`.

**Spec unless stated:** Fang's log form (no winsorizing), 50 states + DC, 2018-2024, AI at t-1, year FE, SEs clustered by state. "All controls" = Fang's controls + the 09d drivers + weather (D3) + gas price to power (D4) + tax break (D6) + retail choice x trend (D7). D4 is withheld for many states, so all-controls rows have 33 areas (N = 204); each is paired with the Fang-controls row on the same sample. Not run: D5 (party control; no scriptable source), Y7 (Queued Up; no hand download).

**Decision rule:** BH q < 0.10 within the family, and AI(t+1) in place of AI(t-1) on the same sample gives |lead| < 0.5 x |lag| with lead p >= 0.10. Everything is an association."""))
    c.append(code(f"""import pandas as pd
from IPython.display import display, Image
pd.set_option('display.width', 220); pd.set_option('display.max_columns', 30); pd.set_option('display.max_colwidth', 70); pd.set_option('display.max_rows', 200)
T = '{T}'; F = '{F}'
R = pd.read_csv(T + 'ff_results.csv')
cols = ['spec', 'ai', 'outcome', 'term', 'ctrlset', 'estimate', 'se', 'pval', 'qval', 'ci_lo', 'ci_hi', 'N', 'n_areas']"""))
    # 1 Step 0
    c.append(md("""## 1. Step 0 and predictions

**Question:** does the existing code still give the four starting numbers?

**What we ran:** Fang's column 6, ln ET_st = b ln AI_st + g' ln X_st + a_s + e_st (state FE, conventional SEs, 2018-2021, 51 areas), on June 2023 and current SEDS; + a linear trend; pet-care employment in place of AI."""))
    c.append(code("display(pd.read_csv(T + 'step0_checks.csv')[['check', 'estimate', 'pval', 'N', 'expected_beta', 'expected_p', 'match']].round(4))"))
    c.append(md("""**Reading:** all four reproduce to rounding, so the run continued. The predictions written before anything else ran (EXPERIMENTS 15.0) were: P1 and P2 near zero (maybe slightly positive at lags 2-3); P3 null or small positive; batteries complement solar; postings correlate weakly with EPRI data-center power, commercial load strongly. Section 8 checks them."""))
    # 2 Part A
    c.append(md("""## 2. Fang extended to 2018-2024: the bridge and the lead check

**Question:** with seven years instead of four, does Fang's positive association come back, and does it survive year effects, a lag and clustering?

**What we ran:** outcome ln ET (current SEDS). A0 Fang col. 6; A1 + linear trend; A2 trend -> year FE; A3 AI(t-1); A4 clustered by state; A5 + AI(t+1) alongside; then the 09 lead rule (AI(t+1) in place of AI(t-1), same sample). For postings (A1), data-center jobs (A2) and the power index (A7), with and without EDU. **Postings caveat:** each year 2022-2025 comes from a different AI Index edition (vendor changes 2019 and 2022; method notes in the 2021, 2023, 2024, 2026 editions; `data/receipts/ai_index.md`)."""))
    c.append(code("""b = pd.read_csv(T + 't_bridge.csv')
display(b.pivot_table(index=['ai', 'spec', 'term'], columns='ctrlset', values=['estimate', 'pval'], aggfunc='first').round(4))"""))
    c.append(md("""**Reading:** on 2018-2024 Fang's own spec gives a *negative* postings coefficient (-0.025, p = 0.048), not +0.035. Year FE make it more negative (-0.060), and the lag with clustering leaves -0.050 (p = 0.094). The lead is as large as the lag (-0.053), so it fails the lead rule: postings track where renewables were already heading, not the other way round. Data-center jobs are null throughout. The power index is positive in Fang's spec (+0.038, p = 0.011) but loses significance once clustered (p = 0.15), and its lead is as large as its lag. Dropping EDU changes nothing material."""))
    # 3 validation
    c.append(md("""## 3. Do the AI measures measure AI power use?

**Question:** across states in 2023, which AI measures line up with independent data-center measures?

**What we ran:** Spearman correlations of A1-A7 (2023) with EPRI 2023 data-center MWh (44 states), the PNNL IM3 atlas (facility count, building and campus footprint), the Anthropic Usage Index (Apr-May 2026 snapshot) and BTOS AI use (2023-2025 mean). Index loadings first. X7: A7's registered sign rule pointed it at *less* commercial load; it was flipped so A7 rises with load (all A7 signs flip, p unchanged). X8 (post hoc): EPRI's percentage share as a second benchmark."""))
    c.append(code("""display(pd.read_csv(T + 'c_index_loadings.csv').round(3))
v = pd.read_csv(T + 'c_validation_spearman.csv')
display(v.pivot_table(index='ai_measure', columns='benchmark', values='spearman').round(2))
display(v.pivot_table(index='ai_measure', columns='benchmark', values='N'))
display(pd.read_csv(T + 'c_rank_gaps_A1_vs_epri.csv'))"""))
    c.append(md("""**Reading:** size measures line up with data-center size: ln data-center jobs (0.62), ln commercial sales (0.60) and ln postings (0.51) all correlate with EPRI MWh and the PNNL facility count. **A7 doesn't:** DC jobs per worker load only 0.08 on it, so it is a commercial-load-intensity index, and it correlates 0.16 with EPRI MWh (0.30 with EPRI's share, post hoc). The prediction "postings weak, commercial load strong" holds only half: commercial sales beat postings slightly (0.60 vs 0.51), and the gap is small. Postings line up best with the Anthropic Usage Index (0.60): they measure AI *use* and talent, not power. The largest A1-vs-EPRI gaps are hosting states with few AI jobs (ND, NE, WY, IA, OR) and the reverse (MD, MA, MI, FL)."""))
    # 4 primary
    c.append(md("""## 4. Primary tests P1-P3 (family "primary", 3 tests)

**Question:** once year effects, a lag and the time-varying drivers are in, is the AI power index associated with wind + solar generation (P1), Fang's ET (P2) or gas generation (P3)?

**What we ran:** Y_st = b A7_s,t-1 + controls + a_s + l_t + e_st, clustered by state, 2018-2024. (a) all controls; (b) Fang's controls (full sample and the (a) sample); (c) no energy price; also without EDU. Postings (A1) side by side. Lead rule for each."""))
    c.append(code("""display(Image(F + 'e_primary_forest.png'))
display(R[(R.block == 'E') & R.spec.str.match(r'P[123]-')][cols + ['note']].round(4))"""))
    c.append(code("""display(pd.read_csv(T + 'g1b_leave_one_state_out.csv').groupby('test').estimate.describe().round(3))"""))
    c.append(md("""**Reading:** none of the three is close: P1 +0.012 (95% CI -0.23 to +0.25), P2 +0.011 (-0.05 to +0.07), P3 +0.016 (-0.08 to +0.11), all q = 0.92. Fang's controls alone, no energy price and no EDU all stay null, and postings in place of A7 are null too. The all-controls sample is small (33 areas, because the gas price to power plants is withheld for many states), and P1 is fragile: dropping North Dakota moves it to +0.36, dropping Virginia to -0.11 (X9, post hoc). That fragility widens the reading; it doesn't change it."""))
    # 5 families
    c.append(md("""## 5. Why no effect? Exploratory families

**What we ran:** F1 distributed lags t..t-3 (sum and joint F). F2 tool (A6) and power (A7) indices in one model. F3 AI x high 2018 renewable share, and AI x CA/TX. F4 batteries. F5 policy channel (RPS at t+1, t+2 on AI) and an RPS positive control (lags 0-5). F6 nine census divisions. F7 tax-break event study for DC jobs and commercial sales. BH within each family; lead rule on every q < 0.10 row."""))
    c.append(code("""display(pd.read_csv(T + 't_families.csv').round(3))
display(Image(F + 'f1_distributed_lags.png'))
display(pd.read_csv(T + 'f1_distributed_lags.csv').round(4))
display(R[R.block.isin(['F2', 'F3', 'F4', 'F5', 'F6', 'F7'])][cols + ['note']].round(4))
display(pd.read_csv(T + 'f7_event_study.csv').round(4))"""))
    c.append(md("""**Reading:** no row passes the decision rule.
- **Delays (F1):** no cumulative sum is significant after BH (smallest q 0.56). Data-center jobs on wind + solar have the largest sum (+0.51, p = 0.071), driven by the t-1 term, and the lag-2/3 pattern the prediction hoped for isn't there.
- **Tool vs power (F2):** the signs do differ (tool index negative on ET and wind + solar; power index positive), but every term is inside its CI around zero (smallest q 0.65).
- **Saturation (F3):** two rows have q < 0.10, and both fail the lead rule. Postings x CA/TX on ET (+0.21) has a lead of +0.23; postings x high-renewables on wind + solar (-0.21) has a lead of -0.26. Both are where-and-when patterns, and CA/TX is two states, so cluster SEs are unreliable there.
- **Batteries (F4):** the prediction holds only in sign. New solar follows last year's batteries (+0.14) and batteries follow last year's new solar (+0.08), both p > 0.25. A7 doesn't predict batteries.
- **Policy (F5):** AI doesn't predict later RPS targets (postings at t+1: -3.1, q 0.19). **The positive control fails:** on 2020-2025 the RPS lags sum to a *negative* number for wind (-0.013 per target point, q 0.02), so our TWFE specification does not recover Deschenes, Malloy & McDonald's known delayed wind effect (X6).
- **Divisions (F6):** pooling to 9 divisions (out-of-state buying) is null, N = 63.
- **Tax breaks (F7):** DC jobs drift up after adoption (+0.19 at year 3) but the joint post F is 1.76 (p 0.15), and commercial sales show significant *pre*-trends. That makes it a weak first stage, as expected."""))
    # 6 robustness
    c.append(md("""## 6. Robustness: state trends, placebos, DML, Oster

**What we ran:** G1 state linear trends; G2 pet-care and distillery employment (t-1) in place of A7; G3 DoubleML partially linear model on first differences, folds by state, lasso / random forest / boosting / ensemble, next to first-difference OLS; G4 Oster's delta (Fang controls vs all controls, R_max = 1.3 x R-tilde, within R-squared); G5 the P1 ladder."""))
    c.append(code("""display(R[R.block.isin(['G1', 'G2'])][cols + ['note']].round(4))
display(pd.read_csv(T + 'g3_dml.csv')[['test', 'outcome', 'method', 'theta', 'se', 'pval', 'ci_lo', 'ci_hi', 'N', 'n_states', 'years']].round(4))
display(pd.read_csv(T + 'g4_oster.csv').round(4))
display(Image(F + 'g5_p1_ladder.png'))"""))
    c.append(md("""READING_G"""))
    # 7 Georgia
    c.append(md("""## 7. Georgia

**What we ran:** P1 and P2 coefficients x Georgia's change in A7(t-1), 2017-2023, against Georgia's actual change in ln wind + solar generation and ln ET, 2018-2024. Profile of A1, A3, A5 and A7: level and rank."""))
    c.append(code("""display(pd.read_csv(T + 'h_georgia_implied_vs_actual.csv').round(4))
display(pd.read_csv(T + 'h_georgia_profile.csv').round(3))"""))
    c.append(md("""**Reading:** Georgia's power index barely moved (+0.04 index units), so the implied change is about zero for both outcomes: at most 0.01 log points for wind + solar against an actual +1.53 (Georgia's utility solar build-out), and at most 0.003 against an actual +0.09 for ET. Georgia ranks 9th in postings (2025), 7th in commercial sales and 14th of 44 in EPRI's 2023 data-center share. It is a large-load state; these models cannot attribute its renewables growth to AI in either direction. Not a forecast."""))
    c.append(md("""## 8. Is there a real link?

READING_FINAL"""))
    c.append(md("""## 9. Wording after the December 2026 audit (prompt 13)

These statements replace any stronger wording above; numbers are in `results/2026-12-02/final_tests/13_summary.md`.
- We **cannot detect a state-level association through 2024**; this replaces "no robust association".
- Where a Fang-sized effect is "ruled out", it is ruled out for a named outcome (renewable energy use, wind + solar generation, or gas generation), never for "renewables" in general.
- **Candidates, not ranked:** timing (the build-out is mostly 2023 onward; data end in 2024), measurement (no AI measure both tracks data-center power and varies over time), and a national effect absorbed by the year effects.
- **Limitations added:** the NAICS 2022 break in data-center jobs (U.S. 518210 jobs jump in 2022), and the gas-price sample loss (EIA withholds the power-plant gas price for many states; the prompt-11 all-controls sample has 33 areas).
- **Descriptive pattern:** data-center growth goes to states whose renewable share is falling (next year's jobs are associated with this year's share; `results/2026-11-04/robustness/`).
- **Simultaneity (Wooldridge ch. 16):** siting responds to cheap, available power, and renewable supply responds to load. Identifying the system needs one variable that shifts siting but not renewables and one that does the reverse; none is in hand. This is a candidate reading of why leads match lags, not a proven one.
- **Trends (Wooldridge 10.5, 18.3):** when AI and renewables both trend upward, a model without year effects can show a positive slope with no link between them. This sits beside the SEDS accounting change as a second reason Fang's +0.0531 does not hold, not as a replacement.
- **Weak tests:** each null is reported with its MDE divided by the F13-H attenuation factor (postings keep 13% of their within-state variation after year effects and controls; 10% noise gives λ = 0.25), so a null reads "a test this weak could miss an effect of size X".
- **Georgia:** these models cannot attribute Georgia's renewables growth to AI in either direction."""))
    return c


def build_11b(date, d, g):
    md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
    part = g.split("\n---\n", 1)[1]
    secs = part.split("\n## ")
    T = f"../results/{d}/fang_focus/tables/"; F = f"../results/{d}/fang_focus/figures/"; B = f"../results/{d}/fang_focus/"
    c = [md(secs[0].strip())]
    c.append(code(f"T11 = '{T}'; F11 = '{F}'; B11 = '{B}'\nR11 = pd.read_csv(T11 + 'ff11b_results.csv')"))
    show = {"1.": "display(Image(F11 + 'x10_primary_A5.png')); display(Image(F11 + 'x10_primary_A1.png'))\ndisplay(R11[R11.block == 'E11b'][cols + ['years', 'note']].round(4))",
            "2.": "display(R11[(R11.block == 'E11b') & (R11.ai == 'A7power') & R11.spec.str.match(r'P[123]-a$')][cols].round(4))",
            "3.": "display(Image(F11 + 'x12_loo_dotplot.png')); display(Image(F11 + 'x12_loo_dotplot_all11b.png'))\nl = pd.read_csv(T11 + 'x12_leave_one_state_out.csv'); display(l[l.moves_gt_1se])",
            "4.": "display(Image(F11 + 'x13_rps_lags.png')); display(R11[R11.block == 'X13'][cols + ['years']].round(4)); display(pd.read_csv(T11 + 'x13_rps_lags_2005_2025.csv').round(4))",
            "5.": "display(R11[R11.block.isin(['G1-11b', 'G2-11b'])][cols].round(4)); display(pd.read_csv(T11 + 'g3_dml_11b.csv')[['test', 'method', 'theta', 'se', 'pval', 'ci_lo', 'ci_hi', 'N', 'n_states']].round(4))\ndisplay(pd.read_csv(T11 + 'g4_oster_11b.csv').round(4)); display(pd.read_csv(T11 + 'h_georgia_11b.csv').round(4)); display(pd.read_csv(T11 + 'f7_event_study_11b.csv').round(3))",
            "6.": "display(pd.read_csv(B11 + 'national_trends.csv')); display(pd.read_csv(B11 + 'map_data.csv').round(3))"}
    for s_ in secs[1:]:
        c.append(md("## " + s_.strip()))
        k = s_.strip()[:2]
        if k in show:
            c.append(code(show[k]))
    return c


def main(date, d11b=None):
    check(date)
    cells = build(date)
    g = open(f"results/{date}/fang_focus/11_summary.md").read()
    g0 = g.split("\n---\n", 1)[0]  # 11-25 part only; the 11b part follows a horizontal rule
    sec = lambda h: g0.split(h, 1)[1].split("\n## ", 1)[0].strip()
    for cell in cells:
        if cell.source == "READING_G":
            cell.source = "**Reading:**\n" + sec("### Reading (robustness)")
        if "READING_FINAL" in cell.source:
            cell.source = cell.source.replace("READING_FINAL", sec("## Is there a real link?"))
    if d11b:
        cells += build_11b(date, d11b, g)
    nb = nbf.v4.new_notebook(); nb.cells = cells
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    p = "notebooks/11_fang_focus.ipynb"; nbf.write(nb, p)
    subprocess.run(["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", p], check=True, cwd=".")
    print("wrote and executed", p)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
