#!/usr/bin/env python3
"""Data for prompts/11_fang_focus.md (EXPERIMENTS.md section 15).

Usage: build_fang_focus_tables.py <raw_dir> <data_dir> <log_dir>

Writes
  <data_dir>/ff_panel.csv          51 areas x 2015-2025: Fang variables, outcomes Y1-Y6, AI measures A1-A5 components,
                                   controls (09d drivers, D3, D4, D6, D7), batteries, new solar
  <data_dir>/ff_validation_2023.csv 51 areas: EPRI 2023 data-center load, PNNL atlas counts and footprint, AEI AUI, BTOS AI use
  <data_dir>/ff_epri_2023.csv      EPRI Table A1 2023 columns as typed from the PDF text, with source column
  <log_dir>/ff_build.log
No imputation: anything a source does not report stays blank. A6 and A7 (principal components) are built in R.
"""
import io, os, re, sqlite3, subprocess, sys, zipfile
import numpy as np, pandas as pd

AREAS = ["AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH",
         "NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]
NAMES = dict(zip(["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho",
                  "Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana",
                  "Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania",
                  "Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"], AREAS))
NOAA = ["AL","AZ","AR","CA","CO","CT","DE","FL","GA","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY",
        "NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]  # nClimDiv state codes 001-048, alphabetical
COAL = {"BIT", "SUB", "LIG", "ANT", "RC", "WC", "SGC"}
DIVISION = {"New England": ["CT","ME","MA","NH","RI","VT"], "Middle Atlantic": ["NJ","NY","PA"], "East North Central": ["IL","IN","MI","OH","WI"],
            "West North Central": ["IA","KS","MN","MO","NE","ND","SD"], "South Atlantic": ["DE","DC","FL","GA","MD","NC","SC","VA","WV"],
            "East South Central": ["AL","KY","MS","TN"], "West South Central": ["AR","LA","OK","TX"], "Mountain": ["AZ","CO","ID","MT","NV","NM","UT","WY"],
            "Pacific": ["AK","CA","HI","OR","WA"]}


def epri(raw, log):
    f = os.path.join(raw, "epri/epri_powering_intelligence_2024_3002028905_dl2026-11-25.pdf")
    txt = subprocess.run(["pdftotext", "-layout", "-f", "28", "-l", "29", f, "-"], capture_output=True, text=True, check=True).stdout
    rows = []
    for line in txt.splitlines():
        m = re.match(r"^\s*([A-Z][A-Za-z ]+?)\s{2,}([\d,]+)\s+([\d.]+)%", line)
        if m and m.group(1).strip() in NAMES:
            rows.append({"state": NAMES[m.group(1).strip()], "epri_dc_mwh_2023": float(m.group(2).replace(",", "")), "epri_dc_pct_ec_2023": float(m.group(3)),
                         "source": "EPRI Powering Intelligence (May 2024), 3002028905, Table A1, printed pp. 27-28 [PDF pp. 28-29], '2023 Load' columns"})
    e = pd.DataFrame(rows)
    assert len(e) == 44 and e.state.is_unique, len(e)
    assert e.loc[e.state == "VA", "epri_dc_pct_ec_2023"].item() == 25.59 and e.loc[e.state == "TX", "epri_dc_mwh_2023"].item() == 21813159
    log.append(f"EPRI Table A1: {len(e)} states; not listed: {sorted(set(AREAS) - set(e.state))}")
    return e


def climdiv(path, code_to_state):
    out = []
    for line in open(path):
        sc, el, yr = int(line[0:3]), line[4:6], int(line[6:10])
        if sc in code_to_state and 2015 <= yr <= 2025:
            v = [float(x) for x in line[10:].split()]
            v = [x for x in v if x > -99]
            out.append({"state": code_to_state[sc], "year": yr, "pdsi": np.mean(v) if len(v) == 12 else np.nan, "pdsi_months": len(v)})
    return pd.DataFrame(out)


def gas_price(raw):
    d = pd.read_excel(os.path.join(raw, "eia_ng/NG_PRI_SUM_A_EPG0_PEU_DMCF_A_dl2026-11-25.xls"), sheet_name="Data 1", header=2)
    d["year"] = pd.to_datetime(d.Date).dt.year
    rows = []
    for c in d.columns[2:-1]:
        nm = c.split(" Natural Gas")[0]
        if nm in NAMES:
            for y, v in zip(d.year, d[c]):
                rows.append({"state": NAMES[nm], "year": y, "gasprice_power_usd_mcf": v})
    return pd.DataFrame(rows)


def read_sheet(zf, prefix, sheet, cols):
    z = zipfile.ZipFile(zf)
    name = [n for n in z.namelist() if n.startswith(prefix)][0]
    d = pd.read_excel(io.BytesIO(z.read(name)), sheet_name=sheet, header=1)
    d = d[[c for c in cols if c in d.columns]]
    return d[d["State"].isin(AREAS)]


def eia860(raw, log):
    vint = {2017: os.path.join(raw, "eia_forms/eia8602017.zip"), 2025: os.path.join(raw, "eia_forms/eia8602025.zip")}
    vint.update({y: os.path.join(raw, f"eia860/eia860{y}_dl2026-11-25.zip") for y in range(2018, 2025)})
    op = {}
    for v, f in sorted(vint.items()):
        d = read_sheet(f, "3_1_Generator", "Operable", ["State", "Plant Code", "Generator ID", "Prime Mover", "Energy Source 1", "Nameplate Capacity (MW)",
                                                          "Operating Year", "Planned Retirement Year"])
        d["Nameplate Capacity (MW)"] = pd.to_numeric(d["Nameplate Capacity (MW)"], errors="coerce")
        d["Planned Retirement Year"] = pd.to_numeric(d["Planned Retirement Year"], errors="coerce")
        op[v] = d
        log.append(f"EIA-860 {v} Operable: {len(d)} generators; batteries (BA) {int((d['Prime Mover'] == 'BA').sum())}")
    # batteries: operable BA MW at end of each vintage year; 2015-2016 rebuilt from the 2017 vintage (operable then, plus retired after)
    bat = [op[v][op[v]["Prime Mover"] == "BA"].groupby("State")["Nameplate Capacity (MW)"].sum().rename("battery_mw").reset_index().assign(year=v) for v in op]
    r17 = read_sheet(vint[2017], "3_1_Generator", "Retired and Canceled", ["State", "Prime Mover", "Status", "Nameplate Capacity (MW)", "Operating Year", "Retirement Year"])
    o17 = op[2017][op[2017]["Prime Mover"] == "BA"]
    for y in (2015, 2016):
        a = o17[pd.to_numeric(o17["Operating Year"], errors="coerce") <= y][["State", "Nameplate Capacity (MW)"]]
        b = r17[(r17["Prime Mover"] == "BA") & (r17.Status == "RE") & (pd.to_numeric(r17["Operating Year"], errors="coerce") <= y)
                & (pd.to_numeric(r17["Retirement Year"], errors="coerce") > y)][["State", "Nameplate Capacity (MW)"]]
        bat.append(pd.concat([a, b]).groupby("State")["Nameplate Capacity (MW)"].sum().rename("battery_mw").reset_index().assign(year=y))
    bat = pd.concat(bat).rename(columns={"State": "state"})
    # coal retired (MW) by retirement year, from the 2025 vintage
    r25 = read_sheet(vint[2025], "3_1_Generator", "Retired and Canceled", ["State", "Status", "Energy Source 1", "Nameplate Capacity (MW)", "Retirement Year"])
    r25 = r25[(r25.Status == "RE") & r25["Energy Source 1"].isin(COAL)]
    r25["year"] = pd.to_numeric(r25["Retirement Year"], errors="coerce")
    coal_ret = r25.groupby(["State", "year"])["Nameplate Capacity (MW)"].sum().rename("coal_retired_mw").reset_index().rename(columns={"State": "state"})
    # delayed coal retirements: planned to retire by year v in vintage v-1, still operable in vintage v with a later or blank planned year
    dl = []
    for v in range(2018, 2026):
        a = op[v - 1][op[v - 1]["Energy Source 1"].isin(COAL) & (op[v - 1]["Planned Retirement Year"] <= v)]
        b = op[v][op[v]["Energy Source 1"].isin(COAL)]
        m = a.merge(b, on=["Plant Code", "Generator ID"], suffixes=("_p", ""))
        m = m[m["Planned Retirement Year"].isna() | (m["Planned Retirement Year"] > v)]
        g = m.groupby("State").agg(coal_delayed_n=("Generator ID", "size"), coal_delayed_mw=("Nameplate Capacity (MW)", "sum")).reset_index()
        dl.append(g.rename(columns={"State": "state"}).assign(year=v))
        log.append(f"Delayed coal retirements {v}: {len(m)} generators, {m['Nameplate Capacity (MW)'].sum():.0f} MW")
    return bat, coal_ret, pd.concat(dl)


def pnnl(raw, log):
    f = [os.path.join(raw, "pnnl_im3", x) for x in os.listdir(os.path.join(raw, "pnnl_im3")) if x.endswith(".gpkg")][0]
    c = sqlite3.connect(f)
    lay = {t: pd.read_sql(f"select id, state_abb, sqft from {t}", c) for t in ("point", "building", "campus")}
    allid = pd.concat(lay.values())
    out = allid.groupby("state_abb").id.nunique().rename("pnnl_facilities").to_frame()
    out["pnnl_building_sqft"] = lay["building"].groupby("state_abb").sqft.sum()
    out["pnnl_campus_sqft"] = lay["campus"].groupby("state_abb").sqft.sum()
    log.append(f"PNNL atlas {os.path.basename(f)}: {allid.id.nunique()} unique ids; states {out.shape[0]}")
    return out.reset_index().rename(columns={"state_abb": "state"})


def main(raw, data, logd):
    log = []
    P = pd.read_csv(os.path.join(data, "out/state_panel_2015_2025.csv"))
    F = pd.read_csv(os.path.join(data, "fang_panel.csv"))
    keep = ["state", "year", "gen_total_mwh", "gen_wind_mwh", "gen_solar_mwh", "gen_gas_mwh", "gen_coal_mwh", "renew_share", "sales_com_mwh", "sales_res_mwh", "land_sqmi"]
    d = F.merge(P[keep], on=["state", "year"], how="left")
    eo = pd.read_csv(os.path.join(data, "extend_outcomes.csv"))[["state", "year", "add_solar_per1000"]]
    d = d.merge(eo, on=["state", "year"], how="left")
    # ---- outcomes ----
    d["Y1_lnET"] = np.log(d.re_bbtu)
    d["Y2_lnWSG"] = np.log(d.wind_bbtu + d.solar_bbtu + d.geothermal_bbtu)
    ws = d.gen_wind_mwh + d.gen_solar_mwh
    d["Y3_lnWS"] = np.log(ws.where(ws > 0))
    d["Y4_renew_share"] = d.renew_share
    d["Y5_lnGas"] = np.log(d.gen_gas_mwh.where(d.gen_gas_mwh > 0))
    log.append(f"Y3 zero wind+solar area-years (left missing): {int((ws <= 0).sum())}; Y5 zero gas: {int((d.gen_gas_mwh <= 0).sum())}")
    # ---- AI measures (components) ----
    d["A1_lnpost"] = np.log(d.ai_postings)
    d["post_per1000"] = d.ai_postings / d.total_jobs * 1000
    d["A2_lnjobs"] = np.log(d.dc_jobs.where(d.dc_jobs > 0))
    d["A3_lncom"] = np.log(d.sales_com_mwh)
    d["A4_comres"] = np.log(d.sales_com_mwh) - np.log(d.sales_res_mwh)
    d["com_pc"] = d.sales_com_mwh / d.population
    e = epri(raw, log)
    d = d.merge(e[["state", "epri_dc_pct_ec_2023"]], on="state", how="left")
    d["A5_epri"] = np.where(d.year < 2023, 0.0, d.epri_dc_pct_ec_2023)
    # ---- 09d drivers ----
    ds = pd.read_csv(os.path.join(data, "extend_drivers_state.csv"))[["state", "wind_cf", "solar_cf", "gas_share_2015"]]
    dn = pd.read_csv(os.path.join(data, "extend_drivers_national.csv"))[["year", "itc_pct", "ptc_pct_of_full", "wind_lcoe_2025usd_mwh", "solar_lcoe_2025usd_mwh", "hh_usd_mmbtu"]]
    rp = pd.read_csv(os.path.join(data, "lbnl_rps_targets.csv"))[["state", "year", "target_pct"]].rename(columns={"target_pct": "rps_target"})
    d = d.merge(ds, on="state", how="left").merge(dn, on="year", how="left").merge(rp, on=["state", "year"], how="left")
    d["drv_solar_lcoe"] = d.solar_cf * d.solar_lcoe_2025usd_mwh
    d["drv_wind_lcoe"] = d.wind_cf * d.wind_lcoe_2025usd_mwh
    d["drv_solar_itc"] = d.solar_cf * d.itc_pct
    d["drv_wind_ptc"] = d.wind_cf * d.ptc_pct_of_full
    d["drv_gas_hh"] = d.gas_share_2015 * d.hh_usd_mmbtu
    # ---- D3 weather ----
    w = pd.read_csv(os.path.join(data, "noaa_degree_days.csv"))
    pf = [os.path.join(raw, "noaa_pdsi", x) for x in os.listdir(os.path.join(raw, "noaa_pdsi"))][0]
    pd_ = climdiv(pf, {i + 1: s for i, s in enumerate(NOAA)})
    d = d.merge(w, on=["state", "year"], how="left").merge(pd_[["state", "year", "pdsi"]], on=["state", "year"], how="left")
    d["lnHDD"], d["lnCDD"] = np.log(d.hdd), np.log(d.cdd)
    # ---- D4 gas price to power ----
    gp = gas_price(raw)
    d = d.merge(gp, on=["state", "year"], how="left")
    d["lnGasP"] = np.log(d.gasprice_power_usd_mcf)
    # ---- D6 tax break ----
    t = pd.read_csv(os.path.join(data, "hand_coded/dc_incentives_coded.csv"))  # moved from data/raw/dc_incentives/ on 2026-11-26 (X14)
    d = d.merge(t[["state", "has_exemption_2024_jlarc", "first_effective_year", "confidence"]].rename(columns={"confidence": "d6_confidence"}), on="state", how="left")
    always = (d.has_exemption_2024_jlarc == 1) & d.first_effective_year.isna()
    d["D6_taxbreak"] = np.where(always, 1, np.where(d.first_effective_year.notna() & (d.year >= d.first_effective_year), 1, 0))
    d.loc[d.state == "DC", "D6_taxbreak"] = 0  # DC: no incentive (NCSL 2026)
    # ---- D7 retail choice x trend ----
    rs = pd.read_csv(os.path.join(data, "extend_restructured.csv"))[["state", "restructured"]]
    d = d.merge(rs, on="state", how="left")
    d["D7_retail_trend"] = d.restructured * (d.year - 2018)
    # ---- batteries, coal ----
    bat, cr, dl = eia860(raw, log)
    cap = pd.read_excel(os.path.join(raw, "eia/existcapacity_annual.xlsx"), header=1)
    cap.columns = ["year", "state", "producer", "source", "generators", "facilities", "nameplate_mw", "summer_mw"]
    cap = cap[(cap.producer == "Total Electric Power Industry") & (cap.source == "All Sources") & cap.state.isin(AREAS)][["state", "year", "nameplate_mw"]]
    cap["nameplate_mw"] = pd.to_numeric(cap.nameplate_mw, errors="coerce")
    d = d.merge(cap.rename(columns={"nameplate_mw": "cap_total_mw"}), on=["state", "year"], how="left").merge(bat, on=["state", "year"], how="left")
    d["battery_mw"] = d.battery_mw.fillna(0)  # a state-year with no BA generator in the EIA-860 operable list has zero operable battery MW
    d["battery_per1000"] = d.battery_mw / d.cap_total_mw * 1000
    d = d.merge(cr, on=["state", "year"], how="left").merge(dl, on=["state", "year"], how="left")
    d["coal_retired_mw"] = d.coal_retired_mw.fillna(0)  # complete generator list: no retired coal unit = 0 MW
    for c in ("coal_delayed_n", "coal_delayed_mw"):
        d[c] = np.where(d.year >= 2018, d[c].fillna(0), np.nan)  # defined only for 2018-2025 (needs the prior vintage)
    d["division"] = d.state.map({s: k for k, v in DIVISION.items() for s in v})
    assert d[["state", "year"]].duplicated().sum() == 0 and len(d) == 561 and d.division.notna().all()
    d.to_csv(os.path.join(data, "ff_panel.csv"), index=False)
    e.to_csv(os.path.join(data, "ff_epri_2023.csv"), index=False)
    # ---- validation cross-section ----
    v = pd.DataFrame({"state": AREAS}).merge(e[["state", "epri_dc_mwh_2023", "epri_dc_pct_ec_2023"]], on="state", how="left").merge(pnnl(raw, log), on="state", how="left")
    a = pd.read_csv(os.path.join(raw, "anthropic_econ_index/aei_us_states_period2026-05_dl2026-11-25.csv"))
    a["state"] = a.region_code.str[3:]
    v = v.merge(a[["state", "anthropic_usage_index"]].rename(columns={"anthropic_usage_index": "aei_aui_2026"}), on="state", how="left")
    b = pd.read_excel(os.path.join(raw, "census_btos/AI_Core_Questions.xlsx"), sheet_name="State Estimates")
    b = b[(pd.to_numeric(b["Question ID"], errors="coerce") == 7) & (b["Answer ID"] == 1)]
    per = [c for c in b.columns if re.fullmatch(r"20(23|24|25)\d\d", str(c))]
    bv = b.set_index("State")[per].apply(lambda s: pd.to_numeric(s.astype(str).str.rstrip("%"), errors="coerce"))
    v = v.merge(pd.DataFrame({"state": bv.index, "btos_ai_use_pct_2023_2025": bv.mean(axis=1).values, "btos_periods": bv.notna().sum(axis=1).values}), on="state", how="left")
    log.append(f"BTOS periods used: {min(per)}-{max(per)} ({len(per)})")
    v.to_csv(os.path.join(data, "ff_validation_2023.csv"), index=False)
    cov = d[d.year.between(2015, 2025)].groupby("year")[["Y1_lnET", "Y3_lnWS", "Y5_lnGas", "A1_lnpost", "A2_lnjobs", "A3_lncom", "A5_epri", "lnEDU" if "lnEDU" in d else "edu_bach_per1000",
                                                       "ep_tetcd", "rps_target", "drv_wind_ptc", "lnHDD", "pdsi", "lnGasP", "D6_taxbreak", "D7_retail_trend", "battery_per1000", "coal_delayed_n"]].count()
    log.append("Coverage (non-missing area-years by year):\n" + cov.to_string())
    os.makedirs(logd, exist_ok=True)
    open(os.path.join(logd, "ff_build.log"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
