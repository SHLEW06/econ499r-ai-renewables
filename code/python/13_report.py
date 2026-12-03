"""13_report.py: prompt 13 Part 5 reporting. No estimation; reads results/<date>/final_tests/*.csv written by 13a-13d.

Usage (project root): python3 code/python/13_report.py <date>
Writes results/<date>/final_tests/13_summary.md, exports/ (final_tests_scorecard.csv, capacity_and_queue_by_state.csv,
market_event_study.csv, ddd_by_fuel.csv, EXPORTS_README.md) and figures/ (one per family + methods diagram; Fira Sans, 16:9, 150 dpi).
"""
import sys, os, math
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

DATE = sys.argv[1]; O = f'results/{DATE}/final_tests/'; FIG = O + 'figures/'; EXP = O + 'exports/'
os.makedirs(FIG, exist_ok=True); os.makedirs(EXP, exist_ok=True)
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'axes.labelcolor': '#333333', 'xtick.color': '#555555', 'ytick.color': '#555555'})
GREY, LIGHT, DARK, ACC = '#9A9A9A', '#CFCFCF', '#4D4D4D', '#C8501E'
FS = (32 / 3, 6)  # 16:9 at 150 dpi = 1600 x 900

rd = lambda f: pd.read_csv(O + f)
A, B, C, D, E = (rd(f'f13{x}_results.csv') for x in 'abcde')
F = rd('f13f_results.csv'); HQ = rd('f13h_quantile.csv'); HA = rd('f13h_attenuation.csv'); HB = rd('f13h_b0_baseline.csv')
GC = rd('f13g_chow.csv'); GE = rd('f13g_event_study.csv'); GR = rd('f13g_reproduce_audit.csv'); F7 = rd('f13f_F7.csv')
DES = rd('f13d_event_study.csv'); EES = rd('f13e_event_study.csv')
ALL = pd.concat([A, B, C, D, E, F], ignore_index=True)
HQ = HQ.assign(test=HQ.ai + ' tau ' + HQ.tau.astype(str), outcome='d ln(wind+solar gen)', estimator='qreg', role=np.where(HQ.spec == 'lag', 'main', HQ.spec))
lam = dict(zip(HA.ai, HA.lambda_noise10))
HQ['lambda10'] = HQ.ai.map(lam); HQ['mde_over_lambda'] = HQ.mde / HQ.lambda10

def fmt(x, d=4):
    if pd.isna(x): return ''
    return f'{x:+.{d}f}' if abs(x) >= 10 ** -d and abs(x) < 1e4 else f'{x:+.2e}'
def fp(x): return '' if pd.isna(x) else ('<0.001' if x < 0.001 else f'{x:.3f}')
def mains(df, fam): return df[(df.family == fam) & (df.role == 'main')]

# ---------------- 13_summary.md ----------------
ORDER = [('F13-H2', 'F13-H: quantile regressions on yearly changes (BH over 6)'),
         ('F13-A', 'F13-A: by fuel, A1 postings (main; BH over 17)'), ('F13-A-A2b', 'F13-A, A2b jobs (secondary measure; own BH)'),
         ('F13-A-A5', 'F13-A, A5 EPRI share (secondary; own BH)'), ('F13-A-A7', 'F13-A, A7 power index (secondary; own BH)'),
         ('F13-A-retest', 'F13-A re-tests (BH over 5)'), ('F13-B', 'F13-B: energy as a whole, A1 (BH over 11)'),
         ('F13-B-A2b', 'F13-B, A2b (secondary; own BH)'), ('F13-B-A5', 'F13-B, A5 (secondary; own BH)'), ('F13-B-A7', 'F13-B, A7 (secondary; own BH)'),
         ('F13-B-relevance', 'F13-B relevance check (BH over 4)'), ('F13-C', 'F13-C: leading indicators, EIA-860M planned and cancelled MW (BH over 12)'),
         ('F13-C-pre', 'F13-C pre-2022 placebo window (BH over 12; never a finding)'), ('F13-D', 'F13-D: triple difference by fuel, EPRI exposure (BH over 4)'),
         ('F13-D-postings', 'F13-D check: postings-growth exposure (BH over 4)'), ('F13-E', 'F13-E: staggered DiD, Callaway-Sant\'Anna (BH over 7)'),
         ('F13-E-SA', 'F13-E Sun-Abraham (BH over 7)'), ('F13-F', 'F13-F: advanced robustness F1-F6 (one BH family)'),
         ('F13-F-LP', 'F13-F local projections (own BH; no lead rule, never a finding)')]
DISPLAY = [('F13-A-retest-gate', 'gate rows'), ('F13-B-relevance-A2b (display)', 'side block'), ('F13-E-notyet (display)', 'not-yet-treated check'),
           ('F13-F-ref', 'base reference rows'), ('F13-F-brms (display)', 'Bayesian partial pooling'), ('F13-F-inference (display)', 'wild bootstrap and Conley'),
           ('F13-F-negctrl-diff (display)', 'AI minus negative-control coefficients')]
src = pd.concat([ALL, HQ], ignore_index=True)

def table(rows, lead=True):
    h = '| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |'
    out = [h, '|' + '---|' * (h.count('|') - 1)]
    for _, r in rows.iterrows():
        if r.status != 'ok':
            out.append(f'| {r.test} | {r.ai} | {r.outcome} | {r.estimator} |  |  |  |  |  |  |  |  |  |  | {r.status}: {str(r.note).replace("post hoc (13) ", "")} |'.replace('|  | FAILED', '| FAILED')); continue
        ld = '' if pd.isna(r.get('lead_est')) else f'{fmt(r.lead_est)} ({fp(r.lead_p)})'
        lr = '' if pd.isna(r.get('lead_rule_pass')) else ('pass' if r.lead_rule_pass in (True, 'True', 1) else 'fail')
        mdl = '' if pd.isna(r.get('mde_over_lambda')) else fmt(r.mde_over_lambda, 3)
        out.append(f'| {r.test} | {r.ai} | {r.outcome} | {r.estimator} | {fmt(r.estimate)} | [{fmt(r.ci_lo)}, {fmt(r.ci_hi)}] | {fp(r.pval)} | {fp(r.get("qval"))} | {ld} | {lr} | '
                   f'{"" if pd.isna(r.N) else int(r.N)} | {"" if pd.isna(r.n_states) else int(r.n_states)} | {fmt(r.get("mde"), 3)} | {mdl} | {"**yes**" if r.get("finding") in (True, "True", 1) else ("no (insufficient support, X13-5)" if r.get("insufficient_support") in (True, "True", 1) else "no")} | ok |')
    return out

def head_counts():
    L = ['| family | tests | FAILED | q < 0.10 | lead rule pass | insufficient support (X13-5) | findings (both, after X13-5) |', '|---|---|---|---|---|---|---|']
    for fam, _ in ORDER:
        m = mains(src, fam); ok = m[m.status == 'ok']
        L.append(f'| {fam} | {len(m)} | {int((m.status != "ok").sum())} | {int((ok.qval < 0.10).sum())} | {int(ok.lead_rule_pass.fillna(False).astype(bool).sum())} | {int(ok.get("insufficient_support", pd.Series(dtype=bool)).fillna(False).astype(bool).sum())} | {int(ok.finding.fillna(False).astype(bool).sum())} |')
    gc = GC[GC.family == 'F13-G-chow']; ge = GE[GE.status == 'ok']
    L.append(f'| F13-G-chow (no lead rule; never a finding) | {len(gc)} | 0 | {int((gc.qval < 0.10).sum())} | n/a | n/a | 0 |')
    L.append(f'| F13-G-event (12 families; no lead rule; never a finding) | {len(ge)} | {int((GE.status != "ok").sum())} | {int((ge.qval < 0.10).sum())} | n/a | n/a | 0 |')
    return L

def findings_section():
    def g(fam, test, df=None):
        d = src if df is None else df; x = d[(d.family == fam) & (d.test == test) & (d.role == 'main')]; assert len(x) == 1, (fam, test); return x.iloc[0]
    def q_(r): return f'q {fp(r.qval)}'
    TW = rd('f13c_timing_wind.csv').set_index('term'); GB = rd('f13_global_bh.csv'); GN = rd('f13_global_bh_counts.csv').set_index('view')
    allr = pd.concat([A, B, C, D]); flag = allr[(allr.role == 'main') & (allr.insufficient_support == True)]
    rem = allr[(allr.role == 'main') & (allr.finding_registered_rule == True) & (allr.finding != True)]
    fnd = src[(src.role == 'main') & (src.finding.fillna(False).astype(bool))]
    big = allr[(allr.role == 'main') & (allr.review_abs_gt10 == True)]
    w, wp = g('F13-C', 'new_planned_mw-wind'), g('F13-C-pre', 'new_planned_mw-wind')
    a7w, a7g = g('F13-A-A7', 'wind-gen'), g('F13-B-A7', 'gasgen')
    bs, bt, bc = g('F13-A-A2b', 'solar-gen'), g('F13-B-A2b', 'totgen'), g('F13-B-A2b', 'co2')
    bsh, bgg = g('F13-A-A2b', 'solar-share'), g('F13-B-A2b', 'gasgen')
    c2, r2b, r2a = g('F13-A-retest', 'R2-A2c'), g('F13-A-retest', 'R2-A2b'), g('F13-A-retest', 'R2-A2a')
    pr, pc = g('F13-B-A2b', 'price-res'), g('F13-B-A2b', 'price-com')
    ix = TW.loc['AI(t-1) x 1[year >= 2022]']
    L = ['## Findings (rewritten in prompt 13b; post hoc rules X13-5 to X13-7)', '',
         f'**Count.** Under the registered rule (BH q < 0.10 within the family and the lead rule) prompt 13 had {len(rem) + len(fnd)} findings. '
         f'X13-5 marks {len(flag)} PPML main rows as insufficient support (fewer than 10 states or 30 nonzero observations, or no convergence); this removes {len(rem)} findings '
         f'({"; ".join(f"{r.family} {r.test}" for _, r in rem.iterrows())}), leaving **{len(fnd)}**: {"; ".join(f"{r.family} {r.test}" for _, r in fnd.iterrows())}. '
         f'In the global view (X13-7, one BH over all {int(GN.loc["after X13-5", "eligible"])} eligible main rows, display only), {int(GN.loc["after X13-5", "pass"])} pass: '
         f'{"; ".join(f"{r.family} {r.test} (global q {fp(r.q_global)})" for _, r in GB[GB.pass_global].iterrows())}. '
         f'Before X13-5 the global view gave {int(GN.loc["before X13-5 (audit count)", "pass"])} of {int(GN.loc["before X13-5 (audit count)", "eligible"])} (the audit\'s 6 of 206 left out the 6 F13-H2 rows; same 6 rows).', '',
         f'- **Primary measure (A1 postings).** One family-level finding, and it is not specific to the AI period: new planned wind MW (EIA-860M, PPML) {fmt(w.estimate, 2)} ({q_(w)}, lead {fmt(w.lead_est, 2)}, p {fp(w.lead_p)}). '
         f'The same test on the pre-2022 placebo window is almost as large, {fmt(wp.estimate, 2)} (p {fp(wp.pval)}, N {int(wp.N)}), and in one pooled 2019-2024 model the AI(t−1) × post-2021 interaction is {fmt(ix.estimate, 3)} (p {fp(ix.pval)}) (X13-6). '
         f'Read it as an association present before the AI period, not specific to it. It does not pass the global view. Nothing else on A1 is a finding (F13-A, B, D, E, F, H).',
         f'- **A7 is the commercial-load index, not an AI measure** (it failed validation, X7). On it, wind generation is {fmt(a7w.estimate, 3)} ({q_(a7w)}) and gas generation {fmt(a7g.estimate, 3)} ({q_(a7g)}): a rising commercial-load index is associated with less wind and less gas generation. These are not AI findings.',
         f'- **Data-center jobs, NAICS-adjusted (A2b), a secondary measure.** Solar generation {fmt(bs.estimate, 2)} ({q_(bs)}), total generation {fmt(bt.estimate, 3)} ({q_(bt)}) and power-sector CO2 {fmt(bc.estimate, 3)} ({q_(bc)}; not a finding). '
         f'The solar share does not move ({fmt(bsh.estimate, 4)}, p {fp(bsh.pval)}), nor does gas generation ({fmt(bgg.estimate, 3)}, p {fp(bgg.pval)}). Read together: states adding data-center jobs are associated with more total generation, solar included, with no shift in the mix. '
         f'Cautions: the campus-county variant (A2c, {int(c2.n_states)} states) is {fmt(c2.estimate, 3)} (p {fp(c2.pval)}); the R2-A2b row fails the lead rule (lead {fmt(r2b.lead_est, 3)}, p {fp(r2b.lead_p)}); '
         f'the retail-price rows (residential {fmt(pr.estimate, 2)}, commercial {fmt(pc.estimate, 2)}) fail the lead rule (leads {fmt(pr.lead_est, 2)}, p {fp(pr.lead_p)}; {fmt(pc.lead_est, 2)}, p {fp(pc.lead_p)}). '
         f'The re-test R2-A2a (jobs with 2022 dropped → ln wind + solar, Fang\'s controls only) is also a family finding, {fmt(r2a.estimate, 3)} ({q_(r2a)}, lead {fmt(r2a.lead_est, 3)}, p {fp(r2a.lead_p)}); with only Fang\'s controls it is the weakest-controlled of the six.',
         '- **Reading.** No AI measure shows an association with the renewable mix that holds across measures, timing and multiple testing. The one primary-measure finding predates the AI period; the data-center-jobs rows describe more generation overall, not a shift toward renewables. Everything is "associated with".', '',
         '### F13-C planned wind beside its placebo (X13-6)', '', '| row | estimate | 95% CI | p | q | N | states |', '|---|---|---|---|---|---|---|',
         f'| F13-C new planned wind, 2019-2024 | {fmt(w.estimate)} | [{fmt(w.ci_lo)}, {fmt(w.ci_hi)}] | {fp(w.pval)} | {fp(w.qval)} | {int(w.N)} | {int(w.n_states)} |',
         f'| F13-C-pre placebo, 2019-2021 | {fmt(wp.estimate)} | [{fmt(wp.ci_lo)}, {fmt(wp.ci_hi)}] | {fp(wp.pval)} | {fp(wp.qval)} | {int(wp.N)} | {int(wp.n_states)} |']
    for t, r in TW.iterrows(): L.append(f'| pooled 2019-2024: {t} | {fmt(r.estimate)} | [{fmt(r.ci_lo)}, {fmt(r.ci_hi)}] | {fp(r.pval)} |  | {int(r.N)} | {int(r.n_states)} |')
    L += ['', '### X13-5 insufficient-support rows (main rows; kept, never findings)', '', '| family | test | AI | estimate | p | states with nonzero outcome | nonzero obs | converged |', '|---|---|---|---|---|---|---|---|']
    for _, r in flag.iterrows(): L.append(f'| {r.family} | {r.test} | {r.ai} | {fmt(r.estimate, 3)} | {fp(r.pval)} | {int(r.nz_states)} | {int(r.nz_obs)} | {"yes" if r.converged in (True, "True") else "no"} |')
    L += ['', '### Main rows with |estimate| > 10 (for review)', '', '| family | test | AI | estimate | p | states with nonzero outcome | nonzero obs | insufficient support |', '|---|---|---|---|---|---|---|---|']
    for _, r in big.iterrows(): L.append(f'| {r.family} | {r.test} | {r.ai} | {fmt(r.estimate, 2)} | {fp(r.pval)} | {int(r.nz_states)} | {int(r.nz_obs)} | {"yes" if r.insufficient_support in (True, "True") else "no"} |')
    return L + ['']

S = [f'# Prompt 13 final tests: summary ({DATE})', '',
     'Every row is **post hoc (13)**, pre-registered in `EXPERIMENTS.md` §17 (commit `08f0126`; deviations X13-1 to X13-7 in §17.1 and §17.11; X13-5 to X13-7 are prompt 13b rules written after seeing the results). '
     'A **finding** is a row with BH q < 0.10 within its family **and** a passing lead rule (|lead| < 0.5·|lag| and lead p ≥ 0.10). Everything is "associated with". '
     'MDE = 2.8 × CI width / 3.92 (80% power, 5% two-sided). MDE/λ divides by the F13-H attenuation factor λ(10% noise) of the AI measure '
     '(A1 0.251; jobs measures use A2 0.804 or their own variant; A5 0.834; A7 0.854), so a null reads "a test this weak, with this much measurement noise, could miss an effect of size MDE/λ". '
     'Binary-treatment designs (fect, synthdid, DDD, staggered DiD) have no λ.', '',
     'Source files: `f13a_results.csv` … `f13f_results.csv`, `f13h_*.csv`, `f13g_*.csv` (all in this folder). Rows reported beside a test (OLD sample, CF-only, other estimators, the lead-check pair) are in the CSVs with `role` ≠ main.', '',
     '## Scorecard', ''] + head_counts() + [''] + findings_section()
S += ['## Part 1 checks', '', f'- `verify.csv`: {int(rd("verify.csv").match.sum())} of {len(rd("verify.csv"))} checks match (stop point A).',
      '- F13-H gate (stop point B): rows 22 and 26 (−0.0496, p 0.094, N 306; −0.0259, p 0.664, N 357) and the attenuation shares 0.134 and 0.510 reproduce to 3 decimals; the NAICS-step λ is 0.894 vs the audit\'s 0.892 (X13-2, not a stop item).', '']
S += ['## F13-H attenuation (display)', '', '| AI | N | states | within var | var(r*) | share left after FE + CF | λ(10%) | λ(25%) | λ(50%) | λ NAICS step |', '|---|---|---|---|---|---|---|---|---|---|']
for _, r in HA.iterrows():
    S.append(f'| {r.ai} | {r.N} | {r.n_states} | {r.within_var:.4f} | {r.rstar_var:.4f} | {r.rstar_share_of_within:.3f} | {r.lambda_noise10:.3f} | {r.lambda_noise25:.3f} | {r.lambda_noise50:.3f} | {"" if pd.isna(r.lambda_2022_step_only) else f"{r.lambda_2022_step_only:.3f}"} |')
S.append('')
for fam, title in ORDER:
    m = mains(src, fam)
    S += [f'## {title}', ''] + table(m) + ['']
for fam, title in DISPLAY:
    m = src[src.family == fam]
    S += [f'### {fam} ({title})', ''] + table(m) + ['']
S += ['## F13-F HonestDiD (display; average post-period effect, relative magnitudes)', '', '| event study | method | M̄ | 95% CI | excludes 0 |', '|---|---|---|---|---|']
for _, r in F7.iterrows():
    S.append(f'| {r.event_study} | {r.method} | {r.Mbar} | [{fmt(r.ci_lo)}, {fmt(r.ci_hi)}] | {"yes" if r.excludes_zero else "no"} |')
S += ['', '## F13-G market signals (descriptive; no lead rule; nothing is a finding)', '',
      f'Audit reproduction: {int(GR.match.sum())} of {len(GR)} values match (event days {int(GR[GR.table=="ai_news_event_days"].match.sum())}/{int((GR.table=="ai_news_event_days").sum())}, '
      f'index changes {int(GR[GR.table=="index_change"].match.sum())}/{int((GR.table=="index_change").sum())} (2 blanks in the audit), loadings {int(GR[GR.table=="ai_factor_loadings"].match.sum())}/{int((GR.table=="ai_factor_loadings").sum())} at 3 decimals; see X13-3).', '',
      '### Chow test of the semiconductor loading, break at 2022-12-01 (registered form: r_i − r_m on r_semi − r_m; BH over 20)', '',
      '| sector | loading 2018-11/2022 | loading 12/2022-2026 | change | NW SE | p | q | N days |', '|---|---|---|---|---|---|---|---|']
for _, r in GC[GC.family == 'F13-G-chow'].iterrows():
    S.append(f'| {r.label} | {r.loading_pre:+.3f} | {r.loading_post:+.3f} | {r.break_est:+.3f} | {r.se_nw:.3f} | {fp(r.pval)} | {fp(r.qval)} | {r.N} |')
S += ['', 'The audit-reproducing form (r_i on r_m and r_semi − r_m) is in `f13g_chow.csv` as `F13-G-chow-withmarket (display)`.', '',
      '### Event study: cumulative abnormal return, % (q within event × window, BH over 21 series)', '', '| event | sector | AR [0] (q) | CAR [0,+1] (q) | CAR [−1,+1] (q) |', '|---|---|---|---|---|']
for (ev, lab), g in GE.groupby(['event', 'label']):
    cell = lambda w: (lambda x: '' if x.empty or x.iloc[0].status != 'ok' else f'{x.iloc[0].car_pct:+.2f} ({fp(x.iloc[0].qval)})')(g[g.window == w])
    S.append(f'| {ev} | {lab} | {cell("[0]")} | {cell("[0,+1]")} | {cell("[-1,+1]")} |')
S += ['', 'Lead-lag of monthly index changes and physical series: `f13g_leadlag.csv` (display). Rolling loadings: `f13g_rolling_loadings.csv`.', '']
open(O + '13_summary.md', 'w').write('\n'.join(S) + '\n')

# ---------------- exports ----------------
sc = pd.concat([ALL[ALL.role == 'main'], HQ[HQ.role == 'main']], ignore_index=True)
sc = sc[['family', 'test', 'ai', 'outcome', 'estimator', 'estimate', 'ci_lo', 'ci_hi', 'pval', 'qval', 'lead_est', 'lead_p', 'lead_rule_pass', 'N', 'n_states', 'mde', 'mde_over_lambda', 'finding', 'status', 'method']]
gc = GC.assign(test=GC.label, ai='semiconductor factor', outcome='loading break 2022-12', estimator='ols-nw', estimate=GC.break_est, ci_lo=GC.break_est - 1.96 * GC.se_nw,
               ci_hi=GC.break_est + 1.96 * GC.se_nw, n_states=np.nan, finding=False)
sc = pd.concat([sc, gc[[c for c in sc.columns if c in gc.columns]]], ignore_index=True)
sc.rename(columns={'pval': 'p', 'qval': 'q', 'lead_est': 'lead', 'n_states': 'states'}).to_csv(EXP + 'final_tests_scorecard.csv', index=False)
cap = pd.read_csv('data/f13_capacity_added.csv'); pa = rd('f13c_planned_annual.csv')
pw = pa.pivot_table(index=['state', 'year'], columns='fuel', values=['new_planned_mw', 'new_canceled_mw', 'planned_stock_dec']).reset_index()
pw.columns = ['_'.join([c for c in col if c]) for col in pw.columns]
cq = cap.merge(pw, on=['state', 'year'], how='left'); cq = cq[cq.year.between(2015, 2026)]
cq.to_csv(EXP + 'capacity_and_queue_by_state.csv', index=False)
GE[['event', 'window', 'series_id', 'label', 'car_pct', 't_stat', 'pval', 'qval', 'beta_mkt', 'sigma_pct', 'est_days', 'status']].to_csv(EXP + 'market_event_study.csv', index=False)
dd = D[D.role.isin(['main', 'beside-estimator'])][['family', 'test', 'ai', 'estimator', 'outcome', 'estimate', 'ci_lo', 'ci_hi', 'pval', 'qval', 'lead_est', 'lead_p', 'lead_rule_pass', 'N', 'n_states']].assign(kind='theta')
de = DES.assign(kind='event_study', ci_lo=DES.estimate - 1.96 * DES.se, ci_hi=DES.estimate + 1.96 * DES.se).rename(columns={'exposure': 'ai'})
pd.concat([dd, de], ignore_index=True).to_csv(EXP + 'ddd_by_fuel.csv', index=False)
open(EXP + 'EXPORTS_README.md', 'w').write(f'''# Prompt 13 explorer exports ({DATE})
Built by `code/python/13_report.py` from the files in `results/{DATE}/final_tests/`. Every row is post hoc (13).
- `final_tests_scorecard.csv`: one row per registered test (role = main) in every family, plus the F13-G Chow rows. `finding` = q < 0.10 and lead rule pass. Columns: family, test, ai, outcome, estimator, estimate, ci_lo, ci_hi, p, q, lead, lead_p, lead_rule_pass, N, states, mde, mde_over_lambda, finding, status, method.
- `capacity_and_queue_by_state.csv`: MW added by fuel (EIA-860M Operating + Retired sheets), cumulative battery MW, MW per 1,000 MW of 2015 capacity, and EIA-860M planned-generator flows by fuel (new planned, new cancellations, December planned stock; 2018 flows are Feb-Dec). **Interconnection-queue columns are absent: LBNL Queued Up was not obtained** (receipt `data/receipts/lbnl_queued_up.md`).
- `market_event_study.csv`: abnormal returns (%) for 21 series (19 sectors, Clean Edge, PHLX Semiconductor) x 4 events x 3 windows, market model on Nasdaq US Benchmark. Index data are not redistributed; only derived returns.
- `ddd_by_fuel.csv`: F13-D theta (kind = theta; PPML main and OLS per-1,000 beside) and event-study coefficients by year (kind = event_study; reference 2022).
''')

# ---------------- figures ----------------
def head(fig, main, sub=''):
    import textwrap
    fig.text(0.01, 0.975, main, ha='left', va='top', fontsize=15, fontweight='semibold', color='#222222')
    if sub: fig.text(0.01, 0.925, textwrap.fill(sub, 190), ha='left', va='top', fontsize=9.5, color='#555555')

def title(fig, fam, n, nf, extra=''):
    t = f'{fam}: {nf} of {n} tests pass BH q < 0.10 and the lead rule' if nf else f'{fam}: none of {n} tests passes BH q < 0.10 and the lead rule'
    head(fig, t, extra)

def lead_rows(df):
    lr = df[df.role.isin(['leadrule-lead'])][['family', 'test', 'ai', 'estimate', 'ci_lo', 'ci_hi']].rename(columns={'estimate': 'ld', 'ci_lo': 'llo', 'ci_hi': 'lhi'})
    return df[df.role == 'main'].merge(lr, on=['family', 'test', 'ai'], how='left')

def multiples(df, fam, fname, extra='', ncol=6, label=lambda r: r.test):
    m = lead_rows(df[df.family == fam]); m = m[m.status == 'ok']; n = len(mains(df, fam)); nf = int(m.finding.fillna(False).astype(bool).sum())
    nrow = math.ceil(len(m) / ncol); fig, axs = plt.subplots(nrow, ncol, figsize=FS, squeeze=False)
    for ax, (_, r) in zip(axs.flat, m.iterrows()):
        c = ACC if r.finding in (True, 'True') else DARK
        ax.errorbar([0], [r.estimate], yerr=[[r.estimate - r.ci_lo], [r.ci_hi - r.estimate]], fmt='o', color=c, ms=5, capsize=0, lw=1.6)
        if not pd.isna(r.ld): ax.errorbar([1], [r.ld], yerr=[[r.ld - r.llo], [r.lhi - r.ld]], fmt='o', mfc='white', color=GREY, ms=5, capsize=0, lw=1.6)
        ax.axhline(0, color=LIGHT, lw=0.8, zorder=0); ax.set_xlim(-0.6, 1.6); ax.set_xticks([0, 1]); ax.set_xticklabels(['lag', 'lead'], fontsize=8)
        ax.set_title(f'{label(r)}\nq {fp(r.qval)}', fontsize=8, color=c); ax.tick_params(axis='y', labelsize=7)
    for ax in list(axs.flat)[len(m):]: ax.axis('off')
    title(fig, fam, n, nf, extra); fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + fname, dpi=150); plt.close(fig)
    return n, nf

FIGS = []
sec = '; '.join(f'{f}: {int(mains(ALL, f).finding.fillna(False).astype(bool).sum())}' for f in ['F13-A-A2b', 'F13-A-A5', 'F13-A-A7', 'F13-A-retest'])
FIGS.append(('F13-A',) + multiples(ALL, 'F13-A', 'f13a_by_fuel.png', f'AI postings (t-1), ALL-13, 2018-2024; lag (filled) beside lead (open), 95% CI. Findings in other F13-A families: {sec}',
                                    label=lambda r: r.test.replace('-', ' ')))
FIGS.append(('F13-B',) + multiples(ALL, 'F13-B', 'f13b_energy.png', 'AI postings (t-1), ALL-13 (no ln energy price for the price outcomes), 2018-2024; lag beside lead, 95% CI'))
FIGS.append(('F13-C',) + multiples(ALL, 'F13-C', 'f13c_leading.png', 'EIA-860M planned and cancelled MW on AI postings (t-1), PPML, 2019-2024 (queue data not obtained); lag beside lead, 95% CI',
                                    label=lambda r: r.test.replace('_mw', '').replace('_', ' ')))
# F13-D: DDD by fuel + pooled event study
fig, (a1, a2) = plt.subplots(1, 2, figsize=FS, gridspec_kw={'width_ratios': [1, 1.4]})
m = lead_rows(D[D.family == 'F13-D']); nf = int(m.finding.fillna(False).astype(bool).sum())
for i, (_, r) in enumerate(m.iterrows()):
    c = ACC if r.finding in (True, 'True') else DARK
    a1.errorbar([r.estimate], [i], xerr=[[r.estimate - r.ci_lo], [r.ci_hi - r.estimate]], fmt='o', color=c, capsize=0, lw=2)
    if not pd.isna(r.ld): a1.errorbar([r.ld], [i - 0.25], xerr=[[r.ld - r.llo], [r.lhi - r.ld]], fmt='o', mfc='white', color=GREY, capsize=0, lw=1.5)
    a1.text(1.0, i, f'q {fp(r.qval)}', fontsize=8, color=c, ha='right', va='center', transform=a1.get_yaxis_transform())
a1.set_yticks(range(len(m))); a1.set_yticklabels([f'{t} vs gas' if t != 'pooled' else 'pooled (3 renewables vs gas)' for t in m.test]); a1.axvline(0, color=LIGHT, lw=0.8)
a1.set_xlabel('θ: PPML, per pp of EPRI 2023 data-center share × post-2023 × renewable'); a1.set_title('DDD estimate by fuel (filled) and pre-period lead (open)', fontsize=10, loc='left')
es = pd.concat([DES[(DES.family == 'F13-D') & (DES.test == 'pooled')], pd.DataFrame({'k': [2022], 'estimate': [0.0], 'se': [0.0]})]).sort_values('k')
a2.errorbar(es.k, es.estimate, yerr=1.96 * es.se, fmt='o-', color=DARK, capsize=0, lw=1.2); a2.axhline(0, color=LIGHT, lw=0.8); a2.axvline(2022.5, color=ACC, lw=1, ls='--')
a2.set_title('Event study, pooled (reference 2022)', fontsize=10, loc='left'); a2.set_xlabel('year')
title(fig, 'F13-D', len(m), nf, 'Triple difference by fuel, EIA-860M MW added, 2015-2025; 95% CI'); fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + 'f13d_ddd_by_fuel.png', dpi=150); plt.close(fig)
FIGS.append(('F13-D', len(m), nf))
# F13-E: CS event studies
ee = EES[(EES.family == 'F13-E') & (EES.estimator == 'cs')]; outs = list(dict.fromkeys(ee.outcome)); m = mains(E, 'F13-E'); nf = int(m.finding.fillna(False).astype(bool).sum())
fig, axs = plt.subplots(2, 4, figsize=FS)
for ax, o in zip(axs.flat, outs):
    g = ee[ee.outcome == o].sort_values('e'); r = m[m.test == o].iloc[0]
    ax.errorbar(g.e, g.estimate, yerr=1.96 * g.se, fmt='o', color=DARK, ms=3, capsize=0, lw=1)
    ax.axhline(0, color=LIGHT, lw=0.8); ax.axvline(-0.5, color=ACC, lw=1, ls='--'); ax.set_title(f'{o}\nATT {fmt(r.estimate, 3)}, q {fp(r.qval)}', fontsize=8); ax.tick_params(labelsize=7)
axs.flat[-1].axis('off')
title(fig, 'F13-E', len(m), nf, 'Callaway-Sant\'Anna dynamic ATT by event time; treated = first Epoch campus ≥ 100 MW (2023-2025 cohorts), never-treated control; 95% CI')
fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + 'f13e_event_studies.png', dpi=150); plt.close(fig); FIGS.append(('F13-E', len(m), nf))
# F13-F: per base, methods F3-F6 + ref
fig, axs = plt.subplots(2, 3, figsize=FS); m_all = lead_rows(F[F.family.isin(['F13-F', 'F13-F-ref'])]); n = len(mains(F, 'F13-F')); nf = int(mains(F, 'F13-F').finding.fillna(False).astype(bool).sum())
for ax, bn in zip(axs.flat, ['P1', 'P2', 'P3', 'H_ec', 'H_ee', 'H_rs']):
    g = m_all[m_all.test.str.endswith('_' + bn) & ~m_all.estimator.isin(['fect-ife', 'synthdid'])]
    g = pd.concat([F[(F.family == 'F13-F-ref') & (F.test == 'base_' + bn)], g]).drop_duplicates('test')
    for i, (_, r) in enumerate(g.iterrows()):
        c = ACC if r.get('finding') in (True, 'True') else DARK
        ax.errorbar([r.estimate], [i], xerr=[[r.estimate - r.ci_lo], [r.ci_hi - r.estimate]], fmt='o', color=c, capsize=0, lw=1.6, ms=4)
        if not pd.isna(r.get('ld')): ax.errorbar([r.ld], [i - 0.3], xerr=[[r.ld - r.llo], [r.lhi - r.ld]], fmt='o', mfc='white', color=GREY, capsize=0, lw=1.2, ms=4)
    ax.set_yticks(range(len(g))); ax.set_yticklabels([t.split('_')[0].replace('base', 'base (ref)') for t in g.test], fontsize=8); ax.axvline(0, color=LIGHT, lw=0.8)
    ax.set_title({'P1': 'P1 ln wind+solar, postings', 'P2': 'P2 ln ET, postings', 'P3': 'P3 ln gas gen, postings', 'H_ec': 'H1 ln_ec, DC jobs', 'H_ee': 'H1 ln_ee, DC jobs', 'H_rs': 'H1 renew_share, DC jobs'}[bn], fontsize=9, loc='left')
    ax.tick_params(axis='x', labelsize=7)
title(fig, 'F13-F', n, nf, 'Lag (filled) beside lead (open), 95% CI: CCE pooled, negative controls, division×year, RTO×year. fect and synthdid ATTs are in 13_summary.md')
fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + 'f13f_robustness.png', dpi=150); plt.close(fig); FIGS.append(('F13-F', n, nf))
# F13-G: market event bars
fig, axs = plt.subplots(1, 4, figsize=FS, sharey=True); g0 = GE[(GE.window == '[0]') & (GE.status == 'ok')]
order = g0.groupby('label').car_pct.mean().sort_values().index
for ax, ev in zip(axs, sorted(g0.event.unique())):
    g = g0[g0.event == ev].set_index('label').reindex(order)
    ax.barh(range(len(g)), g.car_pct, color=[ACC if q < 0.10 else LIGHT for q in g.qval], edgecolor='none'); ax.axvline(0, color=GREY, lw=0.8)
    ax.set_title({'2022-11-30': 'ChatGPT launch', '2023-05-25': 'Nvidia guidance', '2024-09-20': 'Three Mile Island restart deal', '2025-01-27': 'DeepSeek sell-off'}.get(ev, ev) + f'\n{ev}', fontsize=9, loc='left')
    ax.tick_params(labelsize=7)
axs[0].set_yticks(range(len(order))); axs[0].set_yticklabels(order, fontsize=7)
ng = int((g0.qval < 0.10).sum()); per = ', '.join(f'{ev}: {int((g0[g0.event == ev].qval < 0.10).sum())}' for ev in sorted(g0.event.unique()))
head(fig, f'F13-G: {ng} of {len(g0)} day-0 abnormal returns have q < 0.10 (accent)', f'By event: {per}. Market-model abnormal return on the event day, %; descriptive, no lead rule, nothing in F13-G is a finding')
fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + 'f13g_market_events.png', dpi=150); plt.close(fig)
# F13-H: attenuation + quantile
fig, (a1, a2) = plt.subplots(1, 2, figsize=FS); h = HA.sort_values('rstar_share_of_within')
a1.barh(h.ai, h.rstar_share_of_within, color=[ACC if a == 'A1' else LIGHT for a in h.ai]); a1.barh(h.ai, h.lambda_noise10, height=0.3, color=DARK)
for i, (_, r) in enumerate(h.iterrows()): a1.text(max(r.rstar_share_of_within, r.lambda_noise10) + 0.01, i, f'share {r.rstar_share_of_within:.2f}, λ {r.lambda_noise10:.2f}', va='center', fontsize=8)
a1.set_xlim(0, 1.15); a1.set_title('Within variation left after FE and controls (bar) and λ at 10% noise (dark)', fontsize=10, loc='left')
q = HQ[HQ.role == 'main']
for i, (_, r) in enumerate(q.iterrows()):
    a2.errorbar([r.estimate], [i], xerr=[[r.estimate - r.ci_lo], [r.ci_hi - r.estimate]], fmt='o', color=ACC if r.finding in (True, 'True') else DARK, capsize=0, lw=1.6)
    a2.errorbar([r.lead_est], [i - 0.3], fmt='o', mfc='white', color=GREY)
a2.set_yticks(range(len(q))); a2.set_yticklabels([f'{a} τ={t}' for a, t in zip(q.ai, q.tau)]); a2.axvline(0, color=LIGHT, lw=0.8)
a2.set_title('Quantile regression on yearly changes (lag filled, lead open)', fontsize=10, loc='left')
title(fig, 'F13-H', len(q), int(q.finding.fillna(False).astype(bool).sum()), 'Postings (A1) keep only 13% of their within-state variation after year effects and controls; 10% noise would cut a slope to a quarter')
fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(FIG + 'f13h_attenuation_quantile.png', dpi=150); plt.close(fig)
# methods diagram
fig, ax = plt.subplots(figsize=FS); ax.axis('off'); ax.set_xlim(0, 3); ax.set_ylim(0, 10)
cols = {0.02: ('Data', ['Stanford AI Index postings', 'BLS QCEW 518210 (+ PNNL IM3 counties)', 'EPRI 2023 data-center share', 'Epoch AI campuses', 'EIA-923 generation, SEDS',
                         'EIA-860M monthly generator files', 'EIA-861 sales and prices; EPA CO2', 'Controls: EPU, BEA, Census, NCSES, RPS, NOAA', 'FRED Nasdaq sector indexes']),
        1.05: ('Variables', ['A1 ln postings (t-1)', 'A2, A2a/b/c ln DC jobs; DC jobs per 1,000', 'A5 EPRI share x post-2023; DDD exposure', 'Epoch first ≥100 MW year (cohorts)', 'shares, ln generation by fuel',
                             'MW added; planned / cancelled MW', 'sales, prices, CO2, net imports', 'CF, DRV, D3, gas price (ALL-13)', 'daily log returns']),
        2.08: ('Models', ['F13-A, B: TWFE / PPML + lead rule', 'F13-A retest; F13-H attenuation, quantile', 'F13-D triple difference; F1 fect', 'F13-E CS and Sun-Abraham; F2 synthdid', 'F13-A by fuel; F13-B energy',
                          'F13-C leading indicators; F13-D', 'F13-B energy as a whole', 'every regression family', 'F13-G event study, Chow, lead-lag'])}
for x, (hd, items) in cols.items():
    ax.text(x, 9.6, hd, fontsize=13, fontweight='semibold', color=ACC)
    for i, t in enumerate(items):
        y = 8.7 - i * 0.95; ax.add_patch(FancyBboxPatch((x, y - 0.32), 0.9, 0.64, boxstyle='round,pad=0.02', fc='#F2F2F2', ec=LIGHT)); ax.text(x + 0.03, y, t, fontsize=8, va='center', color='#222222', wrap=True)
        if x < 2: ax.annotate('', xy=(x + 1.03, y), xytext=(x + 0.92, y), arrowprops=dict(arrowstyle='->', color=GREY, lw=1))
head(fig, 'Prompt 13 methods: which dataset feeds which variable and which test family')
fig.savefig(FIG + 'f13_methods_diagram.png', dpi=150); plt.close(fig)
print('summary rows:', sum(len(mains(src, f)) for f, _ in ORDER), '| figures:', sorted(os.listdir(FIG)))
for f in FIGS: print(f)
