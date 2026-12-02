"""12_part3_tables.py: prompt 12, Part 3 (complete the reporting). No new estimation.

Reads existing result files and writes the derived quantities the replication review asked for:
  results/<date>/finalize/part3_reporting.csv   tag, value, text, source, note (one row per quantity)
  results/<date>/finalize/part3_fang_subgroups.csv  Fang Table A3 subgroups with both sides, N and our numeric estimates
Usage: python3 code/python/12_part3_tables.py 2026-12-02
"""
import os, re, sys
import numpy as np, pandas as pd
from scipy import stats

date = sys.argv[1]
OUT = f"results/{date}/finalize"; os.makedirs(OUT, exist_ok=True)
rows = []
def add(tag, value=np.nan, text="", source="", note=""):
    rows.append(dict(tag=tag, value=value, text=text, source=source, note=note))

# ---- BH family sizes ----
BT = "results/2026-11-07/extend/s2_bytype_results.csv"; bt = pd.read_csv(BT); b = bt[(bt.family == "bytype") & bt.qval.notna()]
add("bh_m_bytype", len(b), "; ".join(sorted(b.outcome.unique())), BT, "rows with a q-value: main-spec rows, both AI measures pooled in one BH family; ln_gen_geo failed (too little variation); lead-check rows excluded")
add("bh_bytype_outcomes", b.outcome.nunique(), "", BT, "outcomes per AI measure")
IMP = "results/2026-11-07/extend/s3_impact_results.csv"; im = pd.read_csv(IMP)
add("bh_m_impact", im.qval.notna().sum(), "; ".join(sorted(im.outcome.unique())), IMP, "15 outcomes x 2 AI measures")
add("bh_impact_outcomes", im.outcome.nunique(), "", IMP)
IX = "results/2026-11-07/extend/p2b_index_family.csv"; ix = pd.read_csv(IX); a = ix[(ix.status == "ok") & (ix.family == "index") & (ix["sample"] == "all50")]
add("bh_m_index", len(a), "; ".join(sorted(a["index"].unique())), IX, "4 index versions x 34 outcomes (H1 core, by type, impact), one BH family per sample")
add("bh_index_n_indexes", a["index"].nunique(), "", IX); add("bh_index_n_outcomes", a.outcome.nunique(), "", IX)
add("bh_index_failed", ((ix.status == "FAILED") & (ix.family == "index") & (ix["sample"] == "all50")).sum(), "", IX, "too few observations or states")

# ---- state-trends CI (H1 renew_share) ----
STR = "results/2026-11-07/extend/tables/p2_state_trends_side_by_side.csv"; st = pd.read_csv(STR)
r = st[(st.block == "p2h1") & (st.ai_measure == "ai518210") & (st.outcome == "renew_share")].iloc[0]
tc = stats.t.ppf(0.975, 49)
add("strend_h1_renew_ci_lo", r.estimate_twfe_trend - tc * r.se_twfe_trend, source=STR, note="estimate -/+ t(0.975, 49) x clustered SE (50 clusters)")
add("strend_h1_renew_ci_hi", r.estimate_twfe_trend + tc * r.se_twfe_trend, source=STR)
add("strend_h1_renew_N", r.N_twfe_trend, source=STR)

# ---- SEDS decomposition ----
F8 = "results/2026-11-07/fang/fang8_results.csv"; f8 = pd.read_csv(F8)
def t2(suf, out): return f8[f8.tag == f"fang8_t2_c6-{suf}_aipostings_contemp_state_iid_{out}_51s2018_2021_AI"].estimate.iloc[0]
cur, arch, rb, k26 = t2("current", "lnET"), t2("archived", "lnET_arch"), t2("rebuilt", "lnET_rb"), t2("k26", "lnET_k26")
add("seds_share_accounting", (rb - cur) / (arch - cur), f"({rb:.4f} - ({cur:.4f})) / ({arch:.4f} - ({cur:.4f}))", F8, "share of the current-to-archived gap closed by rebuilding the old accounting")
sb = pd.read_csv("data/seds_old_basis.csv"); k = sb[sb.year.between(2015, 2021)]
add("seds_kt_min", k.k_t.min(), source="data/seds_old_basis.csv", note="k_t = fossil-fuel heat rate / 3.412, 2015-2021")
add("seds_kt_max", k.k_t.max(), source="data/seds_old_basis.csv")
add("seds_noncomb_shrink_min", 1 - 1 / k.k_t.min(), source="data/seds_old_basis.csv", note="1 - 1/k_t: how much smaller wind, solar, hydro and geothermal electricity are on the captured-energy basis")
add("seds_noncomb_shrink_max", 1 - 1 / k.k_t.max(), source="data/seds_old_basis.csv")
add("seds_hr_min", k.hr_kbtu_kwh.min() * 1000, source="data/seds_old_basis.csv", note="Btu/kWh"); add("seds_hr_max", k.hr_kbtu_kwh.max() * 1000, source="data/seds_old_basis.csv")
nc = sb[sb.year.between(2018, 2021)]
sh = 1 - nc.re_bbtu_current.sum() / nc.re_bbtu_rebuilt.sum()
add("seds_total_shrink_share", sh, source="data/seds_old_basis.csv", note="how much smaller total renewables are on the current basis than on the rebuilt old basis, 2018-2021, all states pooled")

# ---- Fang subgroups: numeric, both sides ----
SPL = "results/2026-11-07/fang/tables/fang8_splits_table.csv"; sp = pd.read_csv(SPL); sp = sp[sp.ai_measure == "ln AI postings"]
def num(s):
    if not isinstance(s, str): return (np.nan, "", np.nan)
    m = re.match(r"([+-]?[\d.]+)(\**)\s*\(p=([\d.]+)\)", s.strip());
    return (float(m.group(1)), m.group(2), float(m.group(3))) if m else (np.nan, "", np.nan)
def fnum(s):
    if not isinstance(s, str): return (np.nan, np.nan, np.nan)
    m = re.match(r"([+-]?[\d.]+)(?: \(SE ([\d.]+), N (\d+)\))?", s.strip())
    return (float(m.group(1)), float(m.group(2)) if m.group(2) else np.nan, float(m.group(3)) if m.group(3) else np.nan)
SRC = {"Electricity consumption": "EIA retail sales (MWh), 2018-2021 state average vs the 51-area mean (or median)",
       "Electricity price": "EIA average retail price, 2018-2021 state average vs mean (or median)",
       "Net producer (high = producer)": "Net producer if the state's 2018-2021 average EIA in-state generation exceeds its average retail sales (one group per state, all 4 years)",
       "R&D funding": "NSF National Patterns Table 10 total R&D, 2018-2021 state average vs mean (or median)",
       "Per capita income": "BEA per capita personal income, 2018-2021 state average vs mean (or median)",
       "Extreme weather": "NOAA Storm Events records (Excessive Heat, Heat, Extreme Cold/Wind Chill, Cold/Wind Chill) per state-year, 2018-2021 average vs mean (or median)",
       "Extreme weather (episodes, check)": "As above, counting distinct episodes instead of records",
       "Region: West": "Census region", "Region: South": "Census region", "Region: Northeast": "Census region", "Region: Midwest": "Census region"}
out = []
for _, r in sp.iterrows():
    fh, fl = fnum(r.fang_high), fnum(r.fang_low); ah, al = num(r.archived_high), num(r.archived_low)
    out.append(dict(group=r.group, split=r.split, definition=SRC.get(r.group, ""), fang_high=fh[0], fang_high_se=fh[1], fang_high_N=fh[2], fang_low=fl[0], fang_low_se=fl[1], fang_low_N=fl[2],
                    our_high=ah[0], our_high_stars=ah[1], our_high_p=ah[2], our_N_high=r.N_high, our_low=al[0], our_low_stars=al[1], our_low_p=al[2], our_N_low=r.N_low,
                    verdict=r.matches_fang_pattern_archived, source=SPL))
pd.DataFrame(out).to_csv(f"{OUT}/part3_fang_subgroups.csv", index=False)

# ---- relevance: per-state slope model ----
add("relevance_T_per_state", 11, "ln sales_com_pc = sum_s beta_s AI_{s,t-1} 1[state = s] + ctrl4 + state FE + year FE; one slope per state", "code/R/09f_index_addon.R", "each beta_s rests on that state's 11 years (2015-2025)")

# ---- national drivers ----
DRV = "results/2026-11-07/extend/s4_drivers_models.csv"; dv = pd.read_csv(DRV)
terms = dv[(dv.model == "drivers") & (dv.ai_measure == "ai518210") & (dv.outcome == "renew_share") & (dv.term != "AI")].term.tolist()
nat = [t for t in terms if t in ("solar_lcoe", "itc", "hh", "wind_lcoe", "ptc")]; stv = [t for t in terms if t not in nat]
add("drivers_K_total", len(terms), "; ".join(terms), DRV); add("drivers_K_national", len(nat), "; ".join(nat), DRV, "identical across states: identified only from the 11 years")
add("drivers_K_statevarying", len(stv), "; ".join(stv), DRV, "RPS target, and national series x fixed state exposure (2015 gas share, solar and wind capacity factors)")
PF = "results/2026-11-07/extend/s4_path_fit.csv"; pf = pd.read_csv(PF); p = pf[pf.outcome == "renew_share"].iloc[0]
T = int(p.n_years); r2 = p.r_squared
add("drivers_path_T", T, source=PF); add("drivers_path_r2", r2, source=PF)
add("drivers_path_adjr2_k1", 1 - (1 - r2) * (T - 1) / (T - 2), source=PF, note="time-dimension adjusted R2 of year effects on the single fitted driver path (K = 1, T = 11)")
add("drivers_path_adjr2_k5", 1 - (1 - r2) * (T - 1) / (T - len(nat) - 1), source=PF, note="same R2 charged for the 5 national series (K = 5, T = 11)")

# ---- Georgia ----
GIM = "results/2026-11-07/extend/s2_georgia_implied.csv"; g = pd.read_csv(GIM); g = g[(g.outcome == "share_solar") & (g.ai_measure == "ai518210")].iloc[0]
br = bt[bt.tag == "ext_bytype_twfe_ai518210_lag1_ctrl4_w9901_cl-state_share_solar_50s"].iloc[0]
add("ga_solar_coef_ci_hi", br.ci_hi, source=BT); add("ga_solar_coef_ci_lo", br.ci_lo, source=BT)
add("ga_delta_ai_lag", g.ga_delta_ai, source=GIM, note="change in last year's AI over the 2015-2025 outcome window, i.e. jobs per 1,000 in 2024 minus 2014")
add("ga_implied_lo", g.implied_lo, source=GIM); add("ga_implied_hi", g.implied_hi, source=GIM); add("ga_actual_change", g.actual_change, source=GIM)
add("ga_at_most", g.at_most_share_of_actual, f"max(|{g.implied_lo:.4f}|, |{g.implied_hi:.4f}|) / {g.actual_change:.4f}", GIM)

# ---- SDM table ----
SC = "results/2026-11-03/h3_mainspec/sdm_core.csv"; sc = pd.read_csv(SC)
c = sc[sc.tag == "h3_sdm-ML_ai518210_lag1_ctrl4_w9901_ml_renew_share_50s2015_2025_invdist50"].iloc[0]
for nm, est, pv in [("beta", c.b1, c.p_b1), ("theta", c.theta1, c.p_theta1)]:
    se = abs(est) / stats.norm.ppf(1 - pv / 2)
    add(f"sdm_{nm}", est, source=SC); add(f"sdm_{nm}_p", pv, source=SC)
    add(f"sdm_{nm}_ci_lo", est - 1.96 * se, source=SC, note="SE recovered from the reported ML p-value (normal); the SDPDm output does not store it")
    add(f"sdm_{nm}_ci_hi", est + 1.96 * se, source=SC)
add("sdm_rho", c.rho, source=SC); add("sdm_rho_ci_lo", c.rho - 1.96 * c.rho_se, source=SC, note="rho -/+ 1.96 x ML SE"); add("sdm_rho_ci_hi", c.rho + 1.96 * c.rho_se, source=SC)
add("sdm_N", c.N, source=SC)
I1 = "results/2026-11-03/h3_mainspec/indirect_per_1sd.csv"; i1 = pd.read_csv(I1)
r48 = i1[(i1.W_version == "invdist48") & (i1.estimator == "ML")].iloc[0]
add("sdm48_indirect", r48.indirect, source=I1, note="48 contiguous states, inverse distance"); add("sdm48_indirect_p", r48.p, source=I1)
add("sdm_sd_wai", i1[(i1.W_version == "invdist50") & (i1.estimator == "ML")].sd_wai.iloc[0], source=I1, note="within-state SD of W x AI(t-1) after state and year effects")

# ---- IV ----
ST = "results/2026-11-04/stretch/stretch.csv"; s = pd.read_csv(ST)
kp = s[s.tag.str.endswith("first_stage_50s2015_2025_KP_F")].estimate.iloc[0]
add("iv_kp_f", kp, "Kleibergen-Paap rk Wald F, cluster-robust by state", ST,
    "Z_{s,t} = 1000 x share_{s,2015} x N_{-s,t} / N_{-s,2015}: 2015 share of national 518210 jobs times leave-one-out national jobs indexed to 2015 (levels, not growth rates)")

# ---- Lind-Mehlum ----
NLF = "results/2026-11-02/h1/nonlinearity.csv"; nl = pd.read_csv(NLF); LMP = "results/2026-11-09/h1/lm_proper.csv"; lm = pd.read_csv(LMP)
for y in lm[lm.controls == "ctrl4"].outcome:
    t_ = f"nonlin_twfe_ai518210sq_lag1_ctrl4_w9901_cl-state_{y}_50s2015_2025"
    b1 = nl[(nl.tag == t_) & (nl.coef == "ai_dc_per1000_lag1")].iloc[0]; b2 = nl[(nl.tag == t_) & (nl.coef == "ai_sq_lag1")].iloc[0]
    l = lm[(lm.controls == "ctrl4") & (lm.outcome == y)].iloc[0]
    assert abs(b2.estimate - l.b2) < 1e-9, y
    for k_, v_ in [("b1", b1.estimate), ("b2_ci_lo", b2.ci_lo), ("b2_ci_hi", b2.ci_hi), ("xmin", l.ai_min), ("xmax", l.ai_max)]:
        add(f"lm_{y}_{k_}", v_, source=NLF if k_.startswith("b") else LMP)

# ---- learning curve: 2035 global PV GW per path ----
GPL = "results/2026-11-04/georgia_solar/projection_long.csv"; gp = pd.read_csv(GPL)
for pth in ["Low", "Central", "High"]:
    add(f"lc_gw2035_{pth}", gp[(gp.year == 2035) & (gp.path == pth)].global_pv_gw.iloc[0], source=GPL)
GPT = "results/2026-11-04/georgia_solar/projection_table.csv"; pt = pd.read_csv(GPT)
add("lc_n_lr", pt.lr_label.nunique(), "; ".join(pt.lr_label.unique()), GPT); add("lc_n_paths", pt.path.nunique(), source=GPT); add("lc_n_combos", len(pt), source=GPT)

# ---- Epoch coverage ----
EP = "data/epoch_ai_campuses_by_state.csv"; e = pd.read_csv(EP); e2 = e[e.state != "UNRESOLVED"]
add("epoch_sites", e.n_sites.sum(), source=EP); add("epoch_operating", e.n_operating.sum(), source=EP); add("epoch_states", len(e2), source=EP)
add("epoch_current_it_mw", e.current_it_mw.sum(), source=EP); add("epoch_planned_it_mw", e.planned_it_mw.sum(), source=EP)
add("epoch_ga_sites", e[e.state == "GA"].n_sites.iloc[0], source=EP); add("epoch_ga_it_mw", e[e.state == "GA"].current_it_mw.iloc[0], source=EP)

R = pd.DataFrame(rows); R.to_csv(f"{OUT}/part3_reporting.csv", index=False)
print(R[["tag", "value", "text"]].to_string(max_colwidth=90))
