"""paper_numbers.py: one table of every estimate the paper cites, each with its source file and row. No estimation.

Usage (from the project root): python3 code/python/paper_numbers.py <output .md>
Current output: results/2026-12-02/finalize/paper_numbers.md (prompt 12 rows 1-210; prompt 13 rows from 211 on).
"""
import pandas as pd, math, sys
R='results/'
FF=R+'2026-11-25/fang_focus/tables/'; FB=R+'2026-11-26/fang_focus/tables/'
ff=pd.read_csv(FF+'ff_results.csv'); fb=pd.read_csv(FB+'ff11b_results.csv')
rows=[]
def e(x,d=4):
    if pd.isna(x): return ''
    return f'{x:+.{d}f}' if abs(x)>=10**-d else f'{x:+.2e}'
def p(x): return '' if pd.isna(x) else ('<0.001' if x<0.001 else f'{x:.3f}')
def ci(lo,hi,d=4): return f'[{lo:+.{d}f}, {hi:+.{d}f}]'
def add(sec,q,est,cip,n,samp,src,row): rows.append((sec,q,est,cip,n,samp,src,f'`{row}`'))
def tag(df,file,t,sec,q,samp,d=4,with_ci=True,qv=False):
    r=df[df.tag==t]; assert len(r)==1,t; r=r.iloc[0]
    c=f'p {p(r.pval)}'
    if with_ci and not pd.isna(r.ci_lo): c=f'{ci(r.ci_lo,r.ci_hi,d)}; '+c
    if qv and not pd.isna(r.qval): c+='; q '+('<0.001' if r.qval<0.001 else f'{r.qval:.3f}')
    add(sec,q,e(r.estimate,d),c,f'{int(r.N)} ({int(r.n_areas)})',samp,file,t)
F1='results/2026-11-25/fang_focus/tables/ff_results.csv'; F2='results/2026-11-26/fang_focus/tables/ff11b_results.csv'

# --- Earlier phases
h1=pd.read_csv(R+'2026-11-02/h1/h1_core.csv')
for t,q in [('h1_twfe_ai518210_lag1_ctrl4_w9901_cl-state_renew_share_50s2015_2025','H1 AI(t-1) -> renew_share'),
            ('h1_twfe_ai518210_lag1_ctrl4_w9901_cl-state_ln_ec_50s2015_2025','H1 AI(t-1) -> ln_ec'),
            ('h1_twfe_ai518210_lag1_ctrl4_w9901_cl-state_ln_ee_50s2015_2025','H1 AI(t-1) -> ln_ee')]:
    r=h1[h1.tag==t].iloc[0]; add('Zhang test (H1)',q,e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} (50)','TWFE, ctrl4, 2015-2025, clustered by state','results/2026-11-02/h1/h1_core.csv',t)
rb=pd.read_csv(R+'2026-11-04/robustness/robustness.csv')
for t,q in [('rob_placebo_ai518210_lead1_ctrl4_w9901_cl-state_renew_share_50s2015_2024','Lead placebo: AI(t+1) -> renew_share'),
            ('rob_placebo-joint-lag_ai518210_lead1lag1_ctrl4_w9901_cl-state_renew_share_50s2015_2024','Lead + lag together: AI(t-1) term, renew_share'),
            ('rob_placebo-joint-lead_ai518210_lead1lag1_ctrl4_w9901_cl-state_renew_share_50s2015_2024','Lead + lag together: AI(t+1) term, renew_share')]:
    r=rb[rb.tag==t].iloc[0]; add('Zhang test (H1)',q,e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} (50)','TWFE, ctrl4, 2015-2024, clustered by state','results/2026-11-04/robustness/robustness.csv',t)
sd=pd.read_csv(R+'2026-11-03/h3_mainspec/sdm_impacts.csv')
for eff in ['direct','indirect','total']:
    t='h3_sdm-ML_ai518210_lag1_ctrl4_w9901_ml_renew_share_50s2015_2025_invdist50'
    r=sd[(sd.tag==t)&(sd.effect==eff)].iloc[0]
    add('Zhang test (H3)',f'SDM {eff} effect, renew_share (rho {r.rho:.3f})',e(r.plugin),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.p)}','550 (50)','SDM, LYtrans=FALSE, invdist-50, 2015-2025 (main spec)','results/2026-11-03/h3_mainspec/sdm_impacts.csv',f'{t}, effect={eff}')
pl=pd.read_csv(R+'2026-11-04/h3_placebo/placebo_sdm_impacts.csv')
for t,lab,ver in [('h3_sdm-ML-placebo-a_lag_ai518210_lead1lag1_ctrl4_w9901_ml_renew_share_50s2015_2023_invdist50','SDM indirect, W*AI(t-1), renew_share (invdist-50 W)','lag'),
                  ('h3_sdm-ML-placebo-a_lag_ai518210_lead1lag1_ctrl4_w9901_ml_renew_share_48s2015_2023_border48','SDM indirect, W*AI(t-1), renew_share (border W)','lag'),
                  ('h3_sdm-ML-placebo-b_lead_ai518210_lead1lag1_ctrl4_w9901_ml_renew_share_48s2015_2023_border48','SDM indirect, W*AI(t+1), renew_share (border W)','lead')]:
    r=pl[(pl.tag==t)&(pl.effect=='indirect')&(pl.variable==ver)].iloc[0]
    add('Zhang test (H3)',lab,e(r.plugin),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.p)}',f'{int(r.N)}' if not pd.isna(r.N) else '','SDM, 2015-2023 timing sample','results/2026-11-04/h3_placebo/placebo_sdm_impacts.csv',f'{t}, effect=indirect, variable={ver}')

# --- Fang test (Nov 4)
add('Fang test','Fang (2025) Table 2 col. 6, published','+0.0531','p < 0.01 (***)','204 (51)','Fang as published, 2018-2021','results/2026-11-04/fang/RECEIPT.md','line 17 ("Fang, published")')
fr=pd.read_csv(R+'2026-11-04/fang/fang_results.csv')
for t,q,s in [('fang_bridge_s6-noDC_aipostings_lag1_state-year_cl-state_lnET_50s2019_2024_AI','Final spec: ln postings(t-1) -> ln ET','50 states, 2019-2024, state + year FE, clustered'),
              ('fang_bridge_s6-noDC_dcjobs_lag1_state-year_cl-state_lnET_50s2015_2024_AI','Final spec: ln DC jobs(t-1) -> ln ET','50 states, 2015-2024, state + year FE, clustered')]:
    r=fr[fr.tag==t].iloc[0]; add('Fang test',q,e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} (50)',s,'results/2026-11-04/fang/fang_results.csv',t)

# --- Step 0
s0=pd.read_csv(FF+'step0_checks.csv')
for _,r in s0.iterrows():
    add('Step 0 (Fang reproduced)',r.check,e(r.estimate),f'p {p(r.pval)}',f'{int(r.N)} (51)','Fang col. 6 spec, 2018-2021, conventional SEs','results/2026-11-25/fang_focus/tables/step0_checks.csv',r.tag)

# --- Part A bridge
for ai,lab in [('A1post','ln postings'),('A2jobs','ln DC jobs'),('A7power','power index A7')]:
    term={'A1post':'A1_lnpost','A2jobs':'A2_lnjobs','A7power':'A7_power'}[ai]
    for sp,s,sfx in [('A0-fang6','Fang col. 6 (state FE, conventional SEs), 2018-2024',''),('A2-yearFE','+ trend replaced by year FE',''),('A4-cluster','AI(t-1), year FE, clustered by state','_l1'),('leadrule-lead','Lead rule: AI(t+1) in place of AI(t-1), clustered','_f1')]:
        tag(ff,F1,f'ff_A_{sp}_{ai}_Y1_lnET_CF-withEDU_{term}{sfx}','Part A: Fang extended',f'{lab} -> ln ET',s)

# --- Part C validation
sp=pd.read_csv(FF+'c_validation_spearman.csv')
for a in ['A1_lnpost','A2_lnjobs','A3_lncom','A5_epri','A6_tool','A7_power']:
    for b in ['epri_dc_mwh_2023','pnnl_facilities','aei_aui_2026']:
        if a=='A5_epri' and b=='epri_dc_mwh_2023': continue
        r=sp[(sp.ai_measure==a)&(sp.benchmark==b)].iloc[0]
        add('Part C: validation',f'Spearman {a} vs {r.benchmark_label}',f'{r.spearman:+.2f}',f'p {p(r.pval)}',f'{int(r.N)}','Cross-section, 2023 values','results/2026-11-25/fang_focus/tables/c_validation_spearman.csv',f'ai_measure={a}, benchmark={b}')
ld=pd.read_csv(FF+'c_index_loadings.csv')
for _,r in ld[ld['index']=='A7_power'].iterrows():
    add('Part C: validation',f'A7 loading on {r.component} (PC1 share {r.var_share_pc1:.2f})',f'{r.loading:+.3f}','',f'{int(r.N)}',f'Pooled {r.years}; sign per X7','results/2026-11-25/fang_focus/tables/c_index_loadings.csv',f'index=A7_power, component={r.component}')

# --- Part E primary
for P,Y in [('P1','Y3_lnWS'),('P2','Y1_lnET'),('P3','Y5_lnGas')]:
    tag(ff,F1,f'ff_E_{P}-a-all_A7power_{Y}_ALL_A7_power_l1','Part E: primary',f'{P} A7(t-1) -> {Y}, (a) all controls','2018-2024, year FE, clustered; all controls',qv=True)
    tag(ff,F1,f'ff_E_{P}-b-fang_A7power_{Y}_CF_A7_power_l1','Part E: primary',f'{P} A7(t-1) -> {Y}, (b) Fang controls','2018-2024, full sample')
    tag(ff,F1,f'ff_E_leadrule-lag_A7power_{Y}_ALL-{P}_A7_power_l1','Part E: primary',f'{P} lead rule: lag','all controls, lead-check sample')
    tag(ff,F1,f'ff_E_leadrule-lead_A7power_{Y}_ALL-{P}_A7_power_f1','Part E: primary',f'{P} lead rule: lead','all controls, lead-check sample')
    tag(ff,F1,f'ff_E_{P}-a-all_A1post_{Y}_ALL_A1_lnpost_l1','Part E: primary',f'{P} postings(t-1) -> {Y}, all controls','2018-2024, all controls')
tag(ff,F1,'ff_E_Y6-fang-drv_A7power_coal_retired_mw_CF+DRV_A7_power_l1','Part E: side rows','A7(t-1) -> coal MW retired','Fang controls + drivers',d=1)
lo=pd.read_csv(FF+'g1b_leave_one_state_out.csv'); x=lo[lo.test=='P1']
add('Part E: side rows','P1 leave-one-state-out range',f'{x.estimate.min():+.3f} (drop {x.loc[x.estimate.idxmin(),"dropped"]}) to {x.estimate.max():+.3f} (drop {x.loc[x.estimate.idxmax(),"dropped"]})','','','P1 (a) all controls, one state dropped','results/2026-11-25/fang_focus/tables/g1b_leave_one_state_out.csv','test=P1 (min and max of estimate)')
for P in [('P1','Y3_lnWS'),('P2','Y1_lnET'),('P3','Y5_lnGas')]:
    add('Part E: MDE (X17)',f'{P[0]} MDE, A7 (commercial-load index)',{'P1':'0.35','P2':'0.085','P3':'0.14'}[P[0]],'80% power, alpha 0.05; from 95% CI','204 (33)','all controls','EXPERIMENTS.md','§15.9 X17 table')
add('Part E: MDE (X17)','P1 MDE, A5 EPRI share (per pp; x 25.6 for VA)','0.036 (VA ≈ 0.91)','80% power, alpha 0.05; from 95% CI','221 (32)','ALL-11b','EXPERIMENTS.md','§15.9 X17 table')

# --- Part F
fam=pd.read_csv(FF+'t_families.csv')
for _,r in fam.iterrows():
    add('Part F: families',f'Family {r.family}: smallest q ({int(r.tests)} tests)',('<0.001' if r.min_q<0.001 else f'{r.min_q:.3f}'),f'smallest p {p(r.min_p)}; q<0.10: {int(r.n_q_below_010)}','','BH within family','results/2026-11-25/fang_focus/tables/t_families.csv',f'family={r.family}')
tag(ff,F1,'ff_F1_DL-sum_A2jobs_Y3_lnWS_CF_sum_t_to_tm3','Part F: families','F1 DC jobs, sum of lags t..t-3 -> ln wind+solar','Fang controls',qv=True)
for t,q in [('ff_F3_sat-caer_A1post_Y1_lnET_CF+DRV_AIxcaer','F3 postings x CA/TX -> ln ET: lag'),('ff_F3_leadrule-lead-sat-caer_A1post_Y1_lnET_CF+DRV_AIleadxcaer','F3 postings x CA/TX -> ln ET: lead'),
            ('ff_F3_sat-hi_re18_A1post_Y3_lnWS_CF+DRV_AIxhi_re18','F3 postings x high 2018 RE share -> ln wind+solar: lag'),('ff_F3_leadrule-lead-sat-hi_re18_A1post_Y3_lnWS_CF+DRV_AIleadxhi_re18','F3 postings x high 2018 RE share -> ln wind+solar: lead')]:
    tag(ff,F1,t,'Part F: families',q,'Fang controls + drivers',qv=True)
tag(ff,F1,'ff_F5_posctrl-rps-lags0-5_rps_ln_wind_none_sum_l0_l5','Part F: families','RPS positive control 2020-2025: sum lags 0-5 -> ln wind','state + year FE, clustered',qv=True)
tag(ff,F1,'ff_F6_P1-division_A7power_Y3_lnWS_CF_A7_power_l1','Part F: families','F6 P1 at census-division level','9 divisions, clustered by division',qv=True)
tag(ff,F1,'ff_F6_P2-division_A7power_Y1_lnET_CF_A7_power_l1','Part F: families','F6 P2 at census-division level','9 divisions, clustered by division',qv=True)
ev=pd.read_csv(FF+'f7_event_study.csv')
for o in ['A2_lnjobs','A3_lncom']:
    r=ev[ev.outcome==o].iloc[0]
    add('Part F: families',f'F7 tax break -> {o}: post joint F / pre joint F',f'{r.post_F:.2f} / {r.pre_F:.2f}',f'p {p(r.post_p)} / {p(r.pre_p)}',f'{int(r.N)}','event study -3..+3, D6 coding','results/2026-11-25/fang_focus/tables/f7_event_study.csv',f'outcome={o} (any row; F columns)')
r=ev[(ev.outcome=='A2_lnjobs')&(ev.term=='ev_3')].iloc[0]
add('Part F: families','F7 tax break -> ln DC jobs, year +3',e(r.estimate,3),f'p {p(r.pval)}',f'{int(r.N)}','event study, D6 coding','results/2026-11-25/fang_focus/tables/f7_event_study.csv','outcome=A2_lnjobs, term=ev_3')

# --- Part G
for P,Y in [('P1','Y3_lnWS'),('P2','Y1_lnET'),('P3','Y5_lnGas')]:
    tag(ff,F1,f'ff_G1_{P}-statetrends_A7power_{Y}_ALL_A7_power_l1','Part G: robustness',f'G1 {P} + state trends','all controls')
tag(ff,F1,'ff_G2_P1-placebo-ALL_petcare_Y3_lnWS_ALL_lnPet_l1','Part G: robustness','G2 pet-care placebo -> ln wind+solar','all controls',d=3)
tag(ff,F1,'ff_G2_P2-placebo-ALL_distillery_Y1_lnET_ALL_lnDist_l1','Part G: robustness','G2 distillery placebo -> ln ET','all controls')
dm=pd.read_csv(FF+'g3_dml.csv')
for _,r in dm[dm.method.isin(['FD-OLS','DML-ensemble'])].iterrows():
    add('Part G: robustness',f'G3 {r.test} {r.method}',e(r.theta),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} ({int(r.n_states)})',f'first differences, {r.years}','results/2026-11-25/fang_focus/tables/g3_dml.csv',r.tag)
os_=pd.read_csv(FF+'g4_oster.csv')
for _,r in os_.iterrows():
    add('Part G: robustness',f'G4 Oster delta (beta=0), {r.test}; beta* at delta=1',f'{r.delta_for_beta0:.2f}; {r.beta_star_delta1_approx:+.4f}',f'beta {r.beta_restricted:+.4f} -> {r.beta_full:+.4f}',f'{int(r.N)}','restricted = Fang controls; full = all controls','results/2026-11-25/fang_focus/tables/g4_oster.csv',f'test={r.test}')

# --- Part H
gh=pd.read_csv(FF+'h_georgia_implied_vs_actual.csv')
for _,r in gh.iterrows():
    add('Part H: Georgia',f'{r.test} implied change vs actual, {r.outcome} (log points)',f'{r.implied_change:+.4f} vs actual {r.actual_change_2018_2024:+.3f}',ci(r.implied_lo,r.implied_hi),'','A7 change 2017-2023; outcome 2018-2024','results/2026-11-25/fang_focus/tables/h_georgia_implied_vs_actual.csv',f'test={r.test}')

# --- 11b
for P,Y in [('P1','Y3_lnWS'),('P2','Y1_lnET'),('P3','Y5_lnGas')]:
    tag(fb,F2,f'ff11b_E11b_{P}-a_A5epri_{Y}_ALL-11b_A5_epri_l1','11b: A5 EPRI (post hoc)',f'{P} A5(t-1) -> {Y}, ALL-11b','2018-2024, 32 areas',qv=True)
    tag(fb,F2,f'ff11b_E11b_{P}-a_A5epri_{Y}_ALL-11b-noD6_A5_epri_l1','11b: A5 EPRI (post hoc)',f'{P} A5(t-1) -> {Y}, ALL-11b-noD6','2018-2024, 48 areas')
    tag(fb,F2,f'ff11b_E11b_{P}-leadrule-lead_A5epri_{Y}_ALL-11b_A5_epri_f1','11b: A5 EPRI (post hoc)',f'{P} A5 lead rule: lead','ALL-11b, lead-check sample')
    tag(fb,F2,f'ff11b_E11b_{P}-a_A7power_{Y}_ALL-11b_A7_power_l1','11b: A7 new control sets (post hoc)',f'{P} A7(t-1), ALL-11b','32 areas')
tag(fb,F2,'ff11b_E11b_P2-a_A1post_Y1_lnET_ALL-11b_A1_lnpost_l1','11b: A1 postings (post hoc)','P2 postings(t-1) -> ln ET, ALL-11b','32 areas')
tag(fb,F2,'ff11b_E11b_P2-leadrule-lead_A1post_Y1_lnET_ALL-11b_A1_lnpost_f1','11b: A1 postings (post hoc)','P2 postings lead rule: lead','32 areas')
x12=pd.read_csv(FB+'x12_leave_one_state_out.csv')
for P in ['P1','P2']:
    x=x12[(x12.ctrlset=='ALL-11b-noD6')&(x12.ai=='A5epri')&(x12.test==P)]
    mv=','.join(x[x.moves_gt_1se].dropped) or 'none'
    add('11b: leave-one-out (post hoc)',f'{P} A5 drop-one range; states moving it >1 SE: {mv}',f'{x.beta_drop.min():+.4f} to {x.beta_drop.max():+.4f}',f'full {x.beta_full.iloc[0]:+.4f} (SE {x.se_full.iloc[0]:.4f})',f'{int(x.N_full.iloc[0])}','ALL-11b-noD6','results/2026-11-26/fang_focus/tables/x12_leave_one_state_out.csv',f'ctrlset=ALL-11b-noD6, ai=A5epri, test={P}')
for t,q in [('ff11b_X13_rpslags_ln_wind_sum0-5','RPS 2005-2025: sum lags 0-5 -> ln wind'),('ff11b_X13_rpslags_ln_wind_sum3-5','RPS 2005-2025: sum lags 3-5 -> ln wind'),('ff11b_X13_rpslags_ln_ws_sum3-5','RPS 2005-2025: sum lags 3-5 -> ln wind+solar')]:
    tag(fb,F2,t,'11b: RPS positive control (post hoc)',q,'state + year FE, clustered',qv=True)
for t,q in [('ff11b_G2-11b_P1-placebo_petcare_Y3_lnWS_ALL-11b_lnPet_l1','G2 pet-care placebo -> ln wind+solar, ALL-11b'),('ff11b_G2-11b_P2-placebo_distillery_Y1_lnET_ALL-11b_lnDist_l1','G2 distillery placebo -> ln ET, ALL-11b')]:
    tag(fb,F2,t,'11b: robustness (post hoc)',q,'ALL-11b',d=3)
d2=pd.read_csv(FB+'g3_dml_11b.csv')
for _,r in d2[d2.test=='P2'].iterrows():
    add('11b: robustness (post hoc)',f'G3 P2 {r.method}',e(r.theta),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} ({int(r.n_states)})',f'first differences, {r.years}, dc_incentive','results/2026-11-26/fang_focus/tables/g3_dml_11b.csv',r.tag)
e2=pd.read_csv(FB+'f7_event_study_11b.csv')
r=e2[e2.outcome=='A2_lnjobs'].iloc[0]
add('11b: robustness (post hoc)','F7 tax break -> ln DC jobs: post joint F / pre joint F',f'{r.post_F:.2f} / {r.pre_F:.2f}',f'p {p(r.post_p)} / {p(r.pre_p)}',f'{int(r.N)} ({int(r.n_areas)}; {int(r.adopters)} adopters)','dc_incentive coding','results/2026-11-26/fang_focus/tables/f7_event_study_11b.csv','outcome=A2_lnjobs (any row; F columns)')
g2=pd.read_csv(FB+'h_georgia_11b.csv')
for _,r in g2.iterrows():
    add('11b: Georgia (post hoc)',f'{r.test} {r.ai} implied change vs actual, {r.outcome}',f'{r.implied_change:+.4f} vs actual {r.actual_change_2018_2024:+.3f}',ci(r.implied_lo,r.implied_hi),'','ALL-11b','results/2026-11-26/fang_focus/tables/h_georgia_11b.csv',f'test={r.test}, ai={r.ai}')

# --- national trends
nt=pd.read_csv(R+'2026-11-26/fang_focus/national_trends.csv').set_index('year')
for col,lab,y1 in [('ai_postings','AI postings',2025),('dc_jobs','Data-center jobs',2024),('commercial_sales_mwh','Commercial sales (MWh)',2025),('wind_solar_gen_mwh','Wind + solar generation (MWh)',2025),('gas_gen_mwh','Gas generation (MWh)',2025),('battery_mw','Battery MW',2025)]:
    a,b=nt.loc[2018,col],nt.loc[y1,col]
    add('National trends',f'{lab}, 2018 -> {y1}',f'{a:,.0f} -> {b:,.0f} (x{b/a:.2f})','',f'{int(nt.loc[y1,"n_states_"+col])} states in {y1}','national totals','results/2026-11-26/fang_focus/national_trends.csv',f'year=2018 and year={y1}, column {col}')

# ---- Prompt 12, Part 2 (post hoc, EXPERIMENTS.md section 16) ----
F2='results/2026-12-02/finalize/part2_fang_col6_epu.csv'; f2=pd.read_csv(F2)
LAB={'base':'composite EPU (as run)','noEPU':'without ln EPU','EPUS':'state EPU in place of composite','EPUN':'national EPU in place of composite','EPUSN':'state + national EPU'}
for _,r in f2.iterrows():
    sv='June 2023 SEDS' if r.design=='fang6-arch' else 'current SEDS'
    gc='' if pd.isna(r.gap_closed_share) else f'; gap closed {r.gap_closed_share*100:+.0f}%'
    add('12 Part 2.1 (post hoc)',f'Fang col. 6, {sv}, {LAB[r.version]}',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}{gc}',f'{int(r.N)} ({int(r.n_areas)})','Fang col. 6 spec, 2018-2021, conventional SEs',F2,r.tag)
add('12 Part 2.1 (post hoc)','Fang col. 6, June 2023 SEDS, GDP in chained 2012 dollars','not run: file not provided','','','data/raw/bea_archive/ absent','EXPERIMENTS.md','§16.1 (c)')
F3='results/2026-12-02/finalize/part2_lagged_controls.csv'; l2=pd.read_csv(F3)
VL={'i-asrun':'controls at t (as run)','i-asrun-lagsample':'controls at t, lagged-controls sample','ii-lagged':'all controls at t-1','iii-noGDPnoEP':'without GDP and energy price'}
for _,r in l2[l2.version.isin(list(VL))].iterrows():
    lr='' if pd.isna(r.lead_est) else f'; lead {r.lead_est:+.4f} (p {p(r.lead_p)}), lead rule {"pass" if r.lead_rule_pass else "fail"}'
    add('12 Part 2.2 (post hoc)',f'{r.design} {r.ai} -> {r.outcome}: {VL[r.version]}',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}; q {p(r.qval)}{lr}',f'{int(r.N)} ({int(r.n_areas)})',str(r['sample']),F3,r.tag)

# ---- Prompt 12, Part 3 (reporting from existing files; numbers the corrected text cites) ----
PS='results/2026-11-04/h3_placebo/placebo_slx.csv'; ps=pd.read_csv(PS)
for W,nm in [('border48','border W, 48 states'),('invdist50','invdist-50 W')]:
    for th,lab in [('theta_lag','neighbors past AI W*AI(t-1)'),('theta_lead','neighbors future AI W*AI(t+1)')]:
        t=f'h3_slx-placebo-d_both_ai518210_lead1lag1_ctrl4_w9901_cl-state_renew_share_{"48" if W=="border48" else "50"}s2015_2023_{W}_{th}'
        r=ps[ps.tag==t].iloc[0]
        add('Zhang test (H3)',f'SLX timing, {lab}, renew_share ({nm})',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)}','SLX, lag and lead together, no own lead, 2015-2023, clustered',PS,t)
F8='results/2026-11-07/fang/fang8_results.csv'; f8=pd.read_csv(F8)
for suf,out,lab in [('rebuilt','lnET_rb','rebuilt old accounting (k_t = HR_t/3.412, electricity parts)'),('k26','lnET_k26','k = 2.6 check')]:
    t=f'fang8_t2_c6-{suf}_aipostings_contemp_state_iid_{out}_51s2018_2021_AI'; r=f8[f8.tag==t].iloc[0]
    add('Fang test',f'Fang col. 6, {lab}',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} (51)','Fang col. 6 spec, 2018-2021, conventional SEs',F8,t)
P3='results/2026-12-02/finalize/part3_reporting.csv'; p3=pd.read_csv(P3).set_index('tag')
add('Fang test','Share of current-to-June-2023 gap from accounting',f"{p3.loc['seds_share_accounting','value']*100:.0f}%",p3.loc['seds_share_accounting','text'],'','col. 6, AI postings',P3,'tag=seds_share_accounting')
A1='results/2026-11-07/extend/tables/s1_descriptives_vs_tableA1.csv'; a1=pd.read_csv(A1); r=a1[a1.tag=='ext_a1_lnEPU_'].iloc[0]
add('Fang test','ln EPU mean, ours vs Fang Table A1',f'{r["mean"]:.2f} vs {r.fang_mean:.2f}','','204','2018-2021',A1,'tag=ext_a1_lnEPU_')
for k,lab in [('sdm_beta','SDM own AI (beta)'),('sdm_theta','SDM neighbors AI (theta)'),('sdm_rho','SDM rho')]:
    pv=f"; p {p(p3.loc[k+'_p','value'])}" if k+'_p' in p3.index else ''
    add('Zhang test (H3)',f'{lab}, renew_share (invdist-50 W)',e(p3.loc[k,'value']),f"[{p3.loc[k+'_ci_lo','value']:+.4f}, {p3.loc[k+'_ci_hi','value']:+.4f}]{pv}",'550 (50)','SDM, LYtrans=FALSE, main spec; CI from p (beta, theta) or ML SE (rho)',P3,f'tag={k}')

# ---- Prompt 13 (post hoc (13); EXPERIMENTS.md 17; rows from 211 on) ----
assert len(rows)==210, len(rows)
T13='results/2026-12-02/final_tests/'
def r13(df,file,fam,sec,samp_fn):
    for _,r in df[(df.family==fam)&(df.role=='main')].iterrows():
        if r.status!='ok':
            add(sec,f'{fam} {r.test}: {r.ai} -> {r.outcome} ({r.estimator})','FAILED','','',str(r.note).replace('post hoc (13) ',''),file,r.method); continue
        c=f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}'
        if 'qval' in r and not pd.isna(r.qval): c+=f'; q {p(r.qval)}'
        if 'lead_est' in r and not pd.isna(r.lead_est): c+=f'; lead {e(r.lead_est)} (p {p(r.lead_p)}), lead rule {"pass" if r.lead_rule_pass in (True,"True") else "fail"}'
        fl=r.get('finding_registered_rule', r.get('finding'))  # rows 211-573 keep the 17.0 rule; prompt 13b changes are appended from row 574
        if fl in (True,'True'): c+='; **finding**'
        add(sec,f'{fam} {r.test}: {r.ai} -> {r.outcome} ({r.estimator})',e(r.estimate),c,f'{int(r.N)} ({int(r.n_states)})' if not pd.isna(r.n_states) else f'{int(r.N)}',samp_fn(r),file,r.method)
vf=pd.read_csv(T13+'verify.csv'); add('13 Part 1 (post hoc)','verify.csv checks matching',f'{int(vf.match.sum())} of {len(vf)}','','','QCEW cells, EIA generation, Fang col. 6 EPU variants',T13+'verify.csv','all rows')
ea=pd.read_csv(T13+'part1_epu_aggregation.csv')
for _,r in ea.iterrows(): add('13 Part 1 (post hoc)',f'Fang col. 6, composite EPU aggregated as {r.aggregation}',e(r.estimate),f'p {p(r.pval)}','204 (51)','June 2023 SEDS, 2018-2021, iid SEs',T13+'part1_epu_aggregation.csv',f'row {_+1}')
hb=pd.read_csv(T13+'f13h_b0_baseline.csv')
for _,r in hb.iterrows(): add('13 F13-H (post hoc)',f'B0 baseline {r.ai} -> {r.outcome} (audit rows 22/26 gate)',e(r.estimate),f'p {p(r.pval)}',f'{int(r.N)} ({int(r.n_states)})','CF, state + year FE, 2018-2024, clustered',T13+'f13h_b0_baseline.csv',r.method)
ha=pd.read_csv(T13+'f13h_attenuation.csv')
for _,r in ha.iterrows():
    st='' if pd.isna(r.lambda_2022_step_only) else f'; lambda NAICS step {r.lambda_2022_step_only:.3f}'
    add('13 F13-H (post hoc)',f'Attenuation, {r.ai}: share of within variance left after FE + CF; lambda at 10% noise',f'{r.rstar_share_of_within:.3f}; {r.lambda_noise10:.3f}',f'lambda 25% {r.lambda_noise25:.3f}, 50% {r.lambda_noise50:.3f}{st}',f'{int(r.N)} ({int(r.n_states)})','Wooldridge eq. 9.36, B0 Y1 sample',T13+'f13h_attenuation.csv',r.method)
hq=pd.read_csv(T13+'f13h_quantile.csv'); hq=hq.assign(test=hq.ai+' tau '+hq.tau.astype(str),outcome='d ln(wind+solar)',estimator='qreg',role=hq.spec.where(hq.spec!='lag','main'))
r13(hq,T13+'f13h_quantile.csv','F13-H2','13 F13-H (post hoc)',lambda r:'first differences, CF, year dummies, cluster bootstrap 999')
yrs=lambda r: f'{r.get("years","")}, {r.get("ctrlset","")}, clustered by state'.replace(', nan','')
for fl,fams,sec in [('f13a_results.csv',['F13-A-retest-gate'],'13 F13-A (post hoc)')]:
    d=pd.read_csv(T13+fl); d=d.assign(role=d.role.replace({'gate':'main'})); r13(d,T13+fl,fams[0],sec,yrs)
for fl,fams,sec in [('f13a_results.csv',['F13-A','F13-A-retest','F13-A-A2b','F13-A-A5','F13-A-A7'],'13 F13-A (post hoc)'),
                    ('f13b_results.csv',['F13-B','F13-B-relevance','F13-B-A2b','F13-B-A5','F13-B-A7'],'13 F13-B (post hoc)'),
                    ('f13c_results.csv',['F13-C','F13-C-pre'],'13 F13-C (post hoc)'),('f13d_results.csv',['F13-D','F13-D-postings'],'13 F13-D (post hoc)'),
                    ('f13e_results.csv',['F13-E','F13-E-SA'],'13 F13-E (post hoc)'),('f13f_results.csv',['F13-F','F13-F-LP'],'13 F13-F (post hoc)')]:
    d=pd.read_csv(T13+fl)
    for fam in fams: r13(d,T13+fl,fam,sec,yrs)
d=pd.read_csv(T13+'f13f_results.csv')
for fam in ['F13-F-brms (display)','F13-F-inference (display)']:
    d2=d[d.family==fam].assign(role='main'); r13(d2,T13+'f13f_results.csv',fam,'13 F13-F (post hoc)',lambda r: str(r.note).replace('post hoc (13) ','')[:160])
GR=pd.read_csv(T13+'f13g_reproduce_audit.csv')
for tb,g in GR.groupby('table'): add('13 F13-G (post hoc)',f'Audit reproduction: {tb}',f'{int(g.match.sum())} of {len(g)} match','','','see X13-3',T13+'f13g_reproduce_audit.csv',f'table={tb}')
GC=pd.read_csv(T13+'f13g_chow.csv'); GC=GC[GC.family=='F13-G-chow']
for _,r in GC.iterrows(): add('13 F13-G (post hoc)',f'Semiconductor loading break at 2022-12-01, {r.label}: pre {r.loading_pre:+.3f}, post {r.loading_post:+.3f}',e(r.break_est,3),f'NW SE {r.se_nw:.3f}; p {p(r.pval)}; q {p(r.qval)}',f'{int(r.N)} days','r_i - r_m on r_semi - r_m, daily log returns, 2018-2026',T13+'f13g_chow.csv',r.method)
GE=pd.read_csv(T13+'f13g_event_study.csv')
for (ev,w),g in GE[GE.status=='ok'].groupby(['event','window']):
    add('13 F13-G (post hoc)',f'Event {ev}, window {w}: sectors with q < 0.10',f'{int((g.qval<0.10).sum())} of {len(g)}','',f'{len(g)} sectors','market model, 250 days ending 30 days before',T13+'f13g_event_study.csv',f'event={ev}, window={w}')
    for _,r in g[g.qval<0.10].iterrows(): add('13 F13-G (post hoc)',f'Event {ev}, window {w}: {r.label} CAR (%)',f'{r.car_pct:+.2f}',f't {r.t_stat:.2f}; p {p(r.pval)}; q {p(r.qval)}',f'{int(r.est_days)} est. days','market model',T13+'f13g_event_study.csv',r.method)

# ---- Prompt 13b (post hoc (13b), X13-5 to X13-7; rows from 574 on) ----
assert len(rows)==573, len(rows)
S13='13b fixes (post hoc)'
allr=pd.concat([pd.read_csv(T13+f'f13{x}_results.csv') for x in 'abcd'])
mm=allr[allr.role=='main']; fl=mm[mm.insufficient_support==True]; rem=mm[(mm.finding_registered_rule==True)&(mm.finding!=True)]
allf=pd.concat([pd.read_csv(T13+f'f13{x}_results.csv') for x in 'abcdef']+[pd.read_csv(T13+'f13h_quantile.csv')])
nf_old=int(allf.get('finding_registered_rule',allf.finding).fillna(allf.finding).astype(str).eq('True').sum()); nf_new=int(allf.finding.astype(str).eq('True').sum())
add(S13,'Findings (q < 0.10 in family and lead rule): before and after the X13-5 support rule',f'{nf_old} -> {nf_new}','','','all prompt 13 families','results/2026-12-02/final_tests/f13[a-f]_results.csv, f13h_quantile.csv','finding_registered_rule vs finding')
add(S13,'PPML main rows marked insufficient_support (X13-5)',f'{len(fl)} of {int(((mm.estimator=="ppml")&(mm.status=="ok")).sum())}','<10 states or <30 nonzero obs or no convergence','','F13-A to D',T13+'f13[a-d]_results.csv','insufficient_support == TRUE')
for _,r in rem.iterrows():
    add(S13,f'Finding removed by X13-5: {r.family} {r.test} ({r.ai} -> {r.outcome})',e(r.estimate),f'{int(r.nz_states)} states nonzero; {int(r.nz_obs)} nonzero obs; converged {r.converged}',f'{int(r.N)} ({int(r.n_states)})','PPML, ALL-13',T13+('f13a_results.csv' if r.family.startswith('F13-A') else 'f13c_results.csv'),r.method)
TW=pd.read_csv(T13+'f13c_timing_wind.csv')
for _,r in TW.iterrows():
    add(S13,f'Planned wind MW (A1, PPML) pooled 2019-2024: {r.term} (X13-6)',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}',f'{int(r.N)} ({int(r.n_states)})','ALL-13, state + year FE, clustered by state',T13+'f13c_timing_wind.csv',r.method)
GN=pd.read_csv(T13+'f13_global_bh_counts.csv')
for _,r in GN.iterrows(): add(S13,f'Global BH view (X13-7, display): rows passing global q < 0.10 and the lead rule, {r.view}',f'{int(r["pass"])} of {int(r.eligible)}','','','eligible main rows; no display, LP or F13-G',T13+'f13_global_bh_counts.csv',f'view={r.view}')
GB=pd.read_csv(T13+'f13_global_bh.csv')
for _,r in GB[GB.pass_global==True].iterrows():
    add(S13,f'Passes global view: {r.family} {r.test} ({r.ai} -> {r.outcome}, {r.estimator})',e(r.estimate),f'{ci(r.ci_lo,r.ci_hi)}; p {p(r.pval)}; family q {p(r.qval)}; global q {p(r.q_global)}; lead {e(r.lead_est)} (p {p(r.lead_p)})',f'{int(r.N)} ({int(r.n_states)})','2018-2024, ALL-13, clustered by state',T13+'f13_global_bh.csv',r.method)

out=['# Paper numbers','','| # | Section | Quantity | Estimate | 95% CI / p | N (areas) | Sample / spec | Source file | Row |','|---|---|---|---|---|---|---|---|---|']
for i,r in enumerate(rows,1): out.append('| '+' | '.join([str(i)]+[str(c).replace('|','/') for c in r])+' |')
open(sys.argv[1],'w').write('\n'.join(out)+'\n'); print(len(rows),'rows')
