#!/usr/bin/env python3
"""build_final_tests_data.py: prompt 13, Part 2 (data fixes and new outcomes). Receipts in data/receipts/f13_*.md.

Usage (from the project root): python3 econ499r_starter/scripts/build_final_tests_data.py <raw_dir> <out_dir>
  e.g. python3 econ499r_starter/scripts/build_final_tests_data.py data/raw data
Reads raw files only (never writes under raw_dir). Missing values stay NA; nothing is imputed.
Outputs (out_dir/):
  f13_jobs_variants.csv        2.1  ln jobs, dc_break22, variants A2a/A2b/A2c (campus counties)
  f13_postings_editions.csv    2.2  within-edition state share series vs the stitched series
  f13_gasprice_fixed.csv       2.3  gas price to power plants, division mean where the state value is withheld
  f13_capacity_added.csv       2.4  MW added by state x year x fuel (EIA-860M Sep 2026, Operating + Retired sheets); cumulative battery MW
  f13_planned_current.csv      2.5  planned MW by state x fuel x planned year (EIA-860M Sep 2026)
  f13_planned_monthly.csv      2.5  planned stock, new planned entries and new cancellations by state x fuel x month (archived EIA-860M)
  f13_energy_outcomes.csv      2.6  energy-wide outcomes assembled from existing files
  f13_build_log.csv            row counts and checks
"""
import sys, os, re, glob, hashlib
import numpy as np, pandas as pd

RAW, OUT = sys.argv[1], sys.argv[2]
LOG = []
def log(item, key, value): LOG.append({'item': item, 'key': key, 'value': value}); print(f'[{item}] {key}: {value}')

FIPS = dict(zip(["01","02","04","05","06","08","09","10","11","12","13","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","44","45","46","47","48","49","50","51","53","54","55","56"],
                ["AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]))
STATES = sorted(FIPS.values())
YEARS = range(2014, 2026)

# ============ 2.1 jobs variants ============
rows, crows, nat = [], [], {}
G = glob.glob(f'{RAW}/pnnl_im3/*.gpkg')[0]
import sqlite3
con = sqlite3.connect(G)
camp = pd.read_sql('select distinct state_abb, state_id, county_id, county from campus', con); con.close()
camp['fips5'] = camp.state_id.astype(str).str.zfill(2) + camp.county_id.astype(str).str.zfill(3)
log('2.1', 'campus counties (PNNL campus layer)', f'{len(camp)} counties in {camp.state_abb.nunique()} states')
for y in YEARS:
    q = pd.read_csv(f'{RAW}/bls/qcew_{y}_518210.csv', dtype={'area_fips': str, 'disclosure_code': str}, low_memory=False)
    q = q[q.own_code == 5]
    n = q[(q.area_fips == 'US000') & (q.agglvl_code == 18)]
    nat[y] = float(n.annual_avg_emplvl.iloc[0])
    s = q[(q.agglvl_code == 58) & q.area_fips.str.endswith('000')].copy(); s['state'] = s.area_fips.str[:2].map(FIPS)
    for st in STATES:
        r = s[s.state == st]
        sup = len(r) == 0 or str(r.disclosure_code.iloc[0]) == 'N'
        rows.append({'state': st, 'year': y, 'dc_jobs': np.nan if sup else float(r.annual_avg_emplvl.iloc[0]), 'dc_suppressed': int(sup)})
    c = q[q.agglvl_code == 78]
    for _, cc in camp.iterrows():
        r = c[c.area_fips == cc.fips5]
        sup = len(r) == 0 or str(r.disclosure_code.iloc[0]) == 'N'
        crows.append({'state': cc.state_abb, 'year': y, 'fips5': cc.fips5, 'county': cc.county, 'jobs': np.nan if sup else float(r.annual_avg_emplvl.iloc[0]),
                      'suppressed': int(sup), 'absent': int(len(r) == 0)})
J = pd.DataFrame(rows); C = pd.DataFrame(crows)
log('2.1', 'US private 518210 jobs 2021, 2022', f'{nat[2021]:.0f}, {nat[2022]:.0f} (+{100*(nat[2022]/nat[2021]-1):.1f}%)')
J['ln_jobs'] = np.log(J.dc_jobs)
w = J.pivot(index='state', columns='year', values='ln_jobs')
brk = (w[2022] - w[2021]) - (np.log(nat[2022]) - np.log(nat[2021]))
J['dc_break22'] = J.state.map(brk)
J['A2a'] = np.where(J.year == 2022, np.nan, J.ln_jobs)
J['A2b'] = J.ln_jobs - J.dc_break22.fillna(np.nan) * (J.year >= 2022)
J.loc[(J.year >= 2022) & J.dc_break22.isna(), 'A2b'] = np.nan
cs = C.groupby(['state', 'year']).agg(campus_jobs=('jobs', lambda x: x.sum(min_count=len(x)) if x.notna().all() else np.nan),
                                      campus_n_counties=('fips5', 'size'), campus_n_suppressed=('suppressed', 'sum')).reset_index()
J = J.merge(cs, on=['state', 'year'], how='left')
J['A2c'] = np.log(J.campus_jobs.where(J.campus_jobs > 0))
J['us_jobs'] = J.year.map(nat)
for k in ['A2a', 'A2b', 'A2c']:
    log('2.1', f'{k} non-missing state-years 2017-2024', int(J[(J.year.between(2017, 2024))][k].notna().sum()))
log('2.1', 'dc_break22 median / max (state, log points)', f'{brk.median():.3f} / {brk.max():.3f} ({brk.idxmax()})')
log('2.1', 'states with a campus-county series complete 2017-2024',
    int(J[J.year.between(2017, 2024)].groupby('state').A2c.apply(lambda x: x.notna().all()).sum()))
J.to_csv(f'{OUT}/f13_jobs_variants.csv', index=False)
C.to_csv(f'{OUT}/f13_campus_county_jobs.csv', index=False)

# ============ 2.2 postings editions ============
st = pd.read_csv(f'{OUT}/ai_job_postings_state.csv')
NAME2AB = {'Washington': 'WA', 'New York': 'NY', 'Texas': 'TX', 'California': 'CA'}
e = pd.read_csv(f'{RAW}/aiindex/ed2026_fig_4.4.12.csv'); e.columns = ['year', 'share', 'state_name']
e['state'] = e.state_name.map(NAME2AB); e['within_share_pct'] = 100 * e.share.astype(float)
cmp_ = e[e.year.between(2018, 2025)].merge(st[['state', 'year', 'share_pct', 'edition', 'vendor']], on=['state', 'year'], how='left')
cmp_['source_within'] = 'AI Index 2026 ed., Fig. 4.4.12 (one edition, 2010-2025, 4 states)'
cmp_ = cmp_.sort_values(['state', 'year'])
cmp_['d_within'] = cmp_.groupby('state').within_share_pct.diff(); cmp_['d_stitched'] = cmp_.groupby('state').share_pct.diff()
ok = cmp_.dropna(subset=['d_within', 'd_stitched'])
log('2.2', 'corr of year-to-year share changes, within-edition vs stitched (4 states, 2019-2025)', f'{np.corrcoef(ok.d_within, ok.d_stitched)[0,1]:.3f} (n {len(ok)})')
log('2.2', 'mean |level gap| within vs stitched (pp of US share)', f'{(cmp_.within_share_pct - cmp_.share_pct).abs().mean():.3f}')
# 2022 edition sheet: 2019-2021 for all states, one edition (already the stitched source for 2019-2021)
x = pd.read_excel(f'{RAW}/aiindex/ed2022_emsi_burning_glass.xlsx', sheet_name='AI Job Postings by State')
log('2.2', 'ed2022 sheet years (all states, one edition)', ','.join(str(int(v)) for v in sorted(x.Year.dropna().unique())))
cmp_.to_csv(f'{OUT}/f13_postings_editions.csv', index=False)

# ============ 2.3 gas price, division fill ============
ff = pd.read_csv(f'{OUT}/ff_panel.csv')
g = ff[['state', 'year', 'division', 'gasprice_power_usd_mcf']].copy()
g['div_mean_reported'] = g.groupby(['division', 'year']).gasprice_power_usd_mcf.transform('mean')
g['div_n_reported'] = g.groupby(['division', 'year']).gasprice_power_usd_mcf.transform(lambda s: s.notna().sum())
g['gasprice_fixed'] = g.gasprice_power_usd_mcf.fillna(g.div_mean_reported)
g['gasprice_derived'] = (g.gasprice_power_usd_mcf.isna() & g.gasprice_fixed.notna()).astype(int)
g['lnGasP_fix'] = np.log(g.gasprice_fixed)
yy = g[g.year.between(2018, 2024)]
log('2.3', 'state-years 2018-2024 with state value / division fill / still NA',
    f'{int(yy.gasprice_power_usd_mcf.notna().sum())} / {int(yy.gasprice_derived.sum())} / {int(yy.gasprice_fixed.isna().sum())}')
log('2.3', 'jurisdictions withheld every year 2018-2024',
    ','.join(sorted(yy.groupby('state').gasprice_power_usd_mcf.apply(lambda s: s.isna().all()).pipe(lambda s: s[s].index))))
g.to_csv(f'{OUT}/f13_gasprice_fixed.csv', index=False)

# ============ 2.4 / 2.5 EIA-860M ============
BIO = {'AB', 'BLQ', 'OBG', 'OBL', 'OBS', 'WDL', 'WDS', 'LFG', 'MSB'}
def fuel(esc, pm):
    esc = str(esc).strip().upper(); pm = str(pm).strip().upper()
    if esc == 'SUN': return 'solar'
    if esc == 'WND': return 'wind'
    if esc == 'MWH' or pm == 'BA': return 'battery'
    if esc == 'NG': return 'gas'
    if esc == 'WAT' and pm == 'HY': return 'hydro'
    if esc == 'GEO': return 'geothermal'
    if esc in BIO: return 'biomass'
    if esc in {'BIT', 'SUB', 'LIG', 'RC', 'WC', 'ANT', 'SGC'}: return 'coal'
    return 'other'
def read860m(path, sheet):
    raw = pd.read_excel(path, sheet_name=sheet, header=None, dtype=object)
    hdr = next(i for i in range(10) if any(str(v).strip() == 'Plant State' for v in raw.iloc[i].values))
    d = raw.iloc[hdr + 1:].copy(); d.columns = [str(c).strip() for c in raw.iloc[hdr].values]
    d = d[d['Plant State'].isin(STATES)].copy()
    d['mw'] = pd.to_numeric(d['Nameplate Capacity (MW)'], errors='coerce')
    d['fuel'] = [fuel(a, b) for a, b in zip(d['Energy Source Code'], d['Prime Mover Code'])]
    return d
CUR = f'{RAW}/../eia/eia_generators_sep2026.xlsx' if os.path.exists(f'{RAW}/../eia/eia_generators_sep2026.xlsx') else 'data/eia/eia_generators_sep2026.xlsx'
op = read860m(CUR, 'Operating'); rt = read860m(CUR, 'Retired'); pl = read860m(CUR, 'Planned')
for d in (op, rt): d['op_year'] = pd.to_numeric(d['Operating Year'], errors='coerce')
rt['ret_year'] = pd.to_numeric(rt['Retirement Year'], errors='coerce')
both = pd.concat([op.assign(sheet='Operating'), rt.assign(sheet='Retired')])
add = both[both.op_year.between(2010, 2026)].groupby(['Plant State', 'op_year', 'fuel']).mw.sum().unstack('fuel', fill_value=0)
full = pd.MultiIndex.from_product([STATES, range(2010, 2027)], names=['state', 'year'])
add.index.names = ['state', 'year']; add = add.reindex(full, fill_value=0)
add.columns = [f'add_{c}_mw' for c in add.columns]
add_op_only = op[op.op_year.between(2010, 2026)].groupby(['Plant State', 'op_year', 'fuel']).mw.sum().unstack('fuel', fill_value=0)
add_op_only.index.names = ['state', 'year']; add_op_only = add_op_only.reindex(full, fill_value=0)
for f_ in ['solar', 'wind', 'battery', 'gas']:
    add[f'add_{f_}_mw_operating_sheet_only'] = add_op_only.get(f_, 0)
# cumulative battery MW in operation at the end of each year
bo = op[op.fuel == 'battery']; br = rt[rt.fuel == 'battery']
cum = []
for s_ in STATES:
    for y in range(2010, 2027):
        cum.append({'state': s_, 'year': y, 'cum_battery_mw': bo[(bo['Plant State'] == s_) & (bo.op_year <= y)].mw.sum()
                    + br[(br['Plant State'] == s_) & (br.op_year <= y) & (br.ret_year > y)].mw.sum()})
cap = add.reset_index().merge(pd.DataFrame(cum), on=['state', 'year'])
pn = pd.read_csv(f'{RAW}/../out/state_panel_2015_2025.csv') if os.path.exists(f'{RAW}/../out/state_panel_2015_2025.csv') else pd.read_csv('data/out/state_panel_2015_2025.csv')
cap15 = pn[pn.year == 2015].set_index('state').cap_total_mw
cap['cap_total_mw_2015'] = cap.state.map(cap15)
for f_ in ['solar', 'wind', 'battery', 'gas', 'hydro', 'biomass', 'geothermal']:
    if f'add_{f_}_mw' not in cap: cap[f'add_{f_}_mw'] = 0.0
    cap[f'add_{f_}_per1000'] = 1000 * cap[f'add_{f_}_mw'] / cap.cap_total_mw_2015
us = cap[cap.year.between(2022, 2025)].groupby('year')[['add_solar_mw', 'add_battery_mw', 'add_wind_mw', 'add_gas_mw']].sum().round(1)
log('2.4', 'US MW added 2022-2025 (solar/battery/wind/gas; Operating + Retired sheets)', us.to_dict('index'))
log('2.4', 'retired units re-added (MW, 2015-2026 operating years)', round(float(rt[rt.op_year.between(2015, 2026)].mw.sum()), 1))
# cross-check: cumulative battery MW vs EIA-860 annual operable battery MW in ff_panel (battery_mw)
xb = cap.merge(ff[['state', 'year', 'battery_mw']], on=['state', 'year']).dropna(subset=['battery_mw'])
log('2.4', 'corr(cum_battery_mw 860M, battery_mw 860 annual), 2015-2024', f'{xb.cum_battery_mw.corr(xb.battery_mw):.3f} (n {len(xb)})')
cap.to_csv(f'{OUT}/f13_capacity_added.csv', index=False)

pl['planned_year'] = pd.to_numeric(pl['Planned Operation Year'], errors='coerce')
plc = pl.groupby(['Plant State', 'fuel', 'planned_year']).mw.sum().reset_index().rename(columns={'Plant State': 'state'})
plc['snapshot'] = '2026-09'
plc.to_csv(f'{OUT}/f13_planned_current.csv', index=False)
log('2.5', 'planned MW, Sep 2026 file, by fuel', pl.groupby('fuel').mw.sum().round(0).to_dict())

MONTHS = {m: i for i, m in enumerate(['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'], 1)}
arch = [] if os.environ.get('SKIP_ARCHIVE') else sorted(glob.glob(f'{RAW}/eia860m_archive/*_generator20*.xlsx'))
recs, seen_pl, seen_cx = [], set(), set()
def ym(p):
    m = re.match(r'([a-z]+)_generator(\d{4})', os.path.basename(p)); return int(m.group(2)), MONTHS[m.group(1)]
arch = sorted(arch, key=ym); bad = []
for p in arch:
    y, m = ym(p)
    try:
        P = read860m(p, 'Planned')
        xl = pd.ExcelFile(p); cs_ = [s for s in xl.sheet_names if s.lower().startswith('canceled')]
        X = read860m(p, cs_[0]) if cs_ else None
    except Exception as ex:
        bad.append(f'{os.path.basename(p)}: {ex}'); continue
    P['key'] = P['Plant ID'].astype(str) + '|' + P['Generator ID'].astype(str)
    newp = P[~P.key.isin(seen_pl)]; seen_pl.update(P.key)
    first = len(recs) == 0
    stock = P.groupby(['Plant State', 'fuel']).mw.sum()
    newm = newp.groupby(['Plant State', 'fuel']).mw.sum()
    if X is not None:
        X['key'] = X['Plant ID'].astype(str) + '|' + X['Generator ID'].astype(str)
        newx = X[~X.key.isin(seen_cx)]; seen_cx.update(X.key); canc = newx.groupby(['Plant State', 'fuel']).mw.sum()
    else:
        canc = pd.Series(dtype=float)
    idx = stock.index.union(newm.index).union(canc.index)
    for (s_, f_) in idx:
        recs.append({'month': f'{y}-{m:02d}', 'state': s_, 'fuel': f_, 'planned_stock_mw': stock.get((s_, f_), 0.0),
                     'new_planned_mw': np.nan if first else newm.get((s_, f_), 0.0), 'new_canceled_mw': np.nan if first else canc.get((s_, f_), 0.0)})
PM = pd.DataFrame(recs)
log('2.5', 'archived EIA-860M files read / failed', f'{len(arch) - len(bad)} / {len(bad)}' + (f' ({"; ".join(bad[:3])})' if bad else ''))
if len(PM):
    log('2.5', 'archive months covered', f'{PM.month.min()} to {PM.month.max()} ({PM.month.nunique()} months)')
PM.to_csv(f'{OUT}/f13_planned_monthly.csv', index=False)

# ============ 2.6 energy as a whole ============
eo = pd.read_csv(f'{OUT}/extend_outcomes.csv')
keep = ['state', 'year', 'population', 'gen_total_mwh', 'sales_mwh', 'sales_com_mwh', 'ln_sales_com_pc', 'share_gas', 'share_coal', 'price_res_c_kwh',
        'price_com861_c_kwh', 'price_ind_c_kwh', 'ln_co2_power', 'co2_power_t', 'net_imports']
E = eo[keep].copy()
E = E.merge(pn[['state', 'year', 'gen_gas_mwh', 'gen_coal_mwh', 'price_c_kwh']], on=['state', 'year'], how='left')
E['ln_sales_pc'] = np.log(E.sales_mwh / E.population)
E['ln_gen_total'] = np.log(E.gen_total_mwh)
E['ln_gen_gas'] = np.log(E.gen_gas_mwh.where(E.gen_gas_mwh > 0))
E['ln_gen_coal'] = np.log(E.gen_coal_mwh.where(E.gen_coal_mwh > 0))
log('2.6', 'energy outcomes rows / states', f'{len(E)} / {E.state.nunique()}')
E.to_csv(f'{OUT}/f13_energy_outcomes.csv', index=False)

pd.DataFrame(LOG).to_csv(f'{OUT}/f13_build_log.csv', index=False)
print('done')
