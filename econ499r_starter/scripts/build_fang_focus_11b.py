#!/usr/bin/env python3
"""Data for prompt 11b (EXPERIMENTS.md section 15.10, X13-X15).

Usage: build_fang_focus_11b.py <raw_dir> <data_dir> <log_dir>

Writes
  <data_dir>/ff11b_rps_2000_2025.csv   51 areas x 2000-2025: rps_target (larger of LBNL "Total RPS" and "Total CES", x100; 0 if not in file)
  <data_dir>/ff11b_gen_2000_2025.csv   51 areas x 2000-2025: wind, solar, gas, total generation (MWh), EIA state file, Total Electric Power Industry
  <data_dir>/ff11b_iso.csv             51 areas: ISO / region by the X15 capacity rule (EIA-860 2025)
  <data_dir>/ff11b_dc_incentive.csv    51 areas x 2015-2025: dc_incentive (D6 coding; missing for confidence = low)
  <log_dir>/ff11b_build.log
No imputation; a source's blank stays blank.
"""
import io, os, sys, zipfile
import numpy as np, pandas as pd, openpyxl

AREAS = ["AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH",
         "NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"]
ISO = {"CISO": "CAISO", "ERCO": "ERCOT", "PJM": "PJM", "MISO": "MISO", "SWPP": "SPP", "NYIS": "NYISO", "ISNE": "ISO-NE"}


def rps(raw, data, log):
    ws = openpyxl.load_workbook(os.path.join(raw, "lbnl/RPS & CES Targets and Demand_June 2026.xlsx"), read_only=True, data_only=True)["RPS & CES Targets (%)"]
    t = list(ws.iter_rows(values_only=True))
    h = next(r for r in t if r[0] == "State")
    yi = {int(x): j for j, x in enumerate(h) if str(x).replace(".0", "").isdigit()}
    years = sorted(y for y in yi if y <= 2025)
    rp, ce, cur = {}, {}, None
    for r in t[t.index(h) + 1:]:
        cur = r[0] or cur
        lab = str(r[2]).strip() if r[2] else ""
        d = rp if lab.startswith("Total RPS") else ce if lab.startswith("Total CES") else None
        if d is None:
            continue
        for y in years:
            v = r[yi[y]]
            if not isinstance(v, (int, float)):
                sys.exit(f"non-numeric target {cur} {y}: {v!r}")
            d[(cur, y)] = float(v) * 100
    out = pd.DataFrame([dict(state=s, year=y, rps_target=max(rp.get((s, y), 0.0), ce.get((s, y), 0.0)), in_lbnl_file=int(any(k[0] == s for k in list(rp) + list(ce))))
                        for s in AREAS for y in years])
    old = pd.read_csv(os.path.join(data, "lbnl_rps_targets.csv"))[["state", "year", "target_pct"]]
    m = out.merge(old, on=["state", "year"])
    gap = (m.rps_target - m.target_pct).abs().max()
    log.append(f"RPS 2000-2025: years {min(years)}-{max(years)}; states in LBNL file {out[out.in_lbnl_file == 1].state.nunique()}; gate vs lbnl_rps_targets.csv 2015-2025: max |diff| = {gap:.6f} over {len(m)} rows")
    assert len(m) == 561 and gap < 1e-3, gap
    log.append("States with target > 0 by year: " + str(out[out.rps_target > 0].groupby("year").state.nunique().to_dict()))
    out[out.year.between(2000, 2025)].to_csv(os.path.join(data, "ff11b_rps_2000_2025.csv"), index=False)


def gen(raw, data, log):
    g = pd.read_excel(os.path.join(raw, "eia/annual_generation_state.xlsx"), header=1)
    g.columns = ["year", "state", "producer", "source", "mwh"]
    g["state"] = g.state.str.strip().str.upper()
    g = g[(g.producer == "Total Electric Power Industry") & g.state.isin(AREAS) & g.year.between(2000, 2025)]
    gp = g.pivot_table(index=["state", "year"], columns="source", values="mwh", aggfunc="sum")
    out = pd.DataFrame({"gen_wind_mwh": gp.get("Wind"), "gen_solar_mwh": gp.get("Solar Thermal and Photovoltaic"), "gen_gas_mwh": gp.get("Natural Gas"),
                        "gen_total_mwh": gp.get("Total")}).reset_index()
    # a fuel absent from a state-year means EIA reports no generation from it: the state file lists every source a state generates from
    for c in ("gen_wind_mwh", "gen_solar_mwh", "gen_gas_mwh"):
        out[c] = out[c].where(out.gen_total_mwh.isna(), out[c].fillna(0))
    chk = pd.read_csv(os.path.join(data, "out/state_panel_2015_2025.csv"))[["state", "year", "gen_wind_mwh", "gen_solar_mwh", "gen_gas_mwh"]]
    m = out.merge(chk, on=["state", "year"], suffixes=("", "_p"))
    gap = max((m[c] - m[c + "_p"]).abs().max() for c in ("gen_wind_mwh", "gen_solar_mwh", "gen_gas_mwh"))
    log.append(f"Generation 2000-2025: {len(out)} rows; gate vs panel 2015-2025 max |diff| = {gap:.3f} MWh over {len(m)} rows")
    assert len(m) == 561 and gap < 1e-6
    out.to_csv(os.path.join(data, "ff11b_gen_2000_2025.csv"), index=False)


def iso(raw, data, log):
    z = zipfile.ZipFile(os.path.join(raw, "eia_forms/eia8602025.zip"))
    pl = pd.read_excel(io.BytesIO(z.read("2___Plant_Y2025.xlsx")), header=1)[["Plant Code", "State", "NERC Region", "Balancing Authority Code"]]
    gn = pd.read_excel(io.BytesIO(z.read("3_1_Generator_Y2025.xlsx")), sheet_name="Operable", header=1)[["Plant Code", "Nameplate Capacity (MW)"]]
    gn["mw"] = pd.to_numeric(gn["Nameplate Capacity (MW)"], errors="coerce")
    d = gn.merge(pl, on="Plant Code", how="left")
    d = d[d.State.isin(AREAS)]
    tot = d.groupby("State").mw.sum()
    rows = []
    for s in AREAS:
        x = d[d.State == s]
        ba = x.groupby("Balancing Authority Code").mw.sum()
        isos = ba[ba.index.isin(ISO)]
        share = isos.sum() / tot[s] if s in tot else np.nan
        nr = x.groupby("NERC Region").mw.sum()
        nerc = nr.idxmax() if len(nr) else None  # AK, HI: no NERC region in EIA-860
        if share >= 0.5:
            lab = ISO[isos.idxmax()]
        elif nerc == "SERC":
            lab = "SERC-other"
        else:
            lab = "none"
        rows.append(dict(state=s, iso=lab, iso_capacity_share=round(share, 3), top_iso=ISO.get(isos.idxmax()) if len(isos) else None,
                         top_iso_share=round(isos.max() / tot[s], 3) if len(isos) else 0.0, plurality_nerc_region=nerc, capacity_mw_2025=round(tot.get(s, np.nan), 1),
                         rule="ISO with most capacity if ISO share >= 50%; else SERC-other if SERC is the largest NERC region; else none (EIA-860 2025, operable nameplate)"))
    out = pd.DataFrame(rows)
    log.append("ISO assignment: " + str(out.iso.value_counts().to_dict()))
    log.append(out[["state", "iso", "iso_capacity_share", "top_iso", "top_iso_share", "plurality_nerc_region"]].to_string(index=False))
    out.to_csv(os.path.join(data, "ff11b_iso.csv"), index=False)


def dc_incentive(data, log):
    t = pd.read_csv(os.path.join(data, "hand_coded/dc_incentives_coded.csv"))
    rows = []
    for _, r in t.iterrows():
        for y in range(2015, 2026):
            if r.confidence == "low":
                v = np.nan
            elif r.has_exemption_2024_jlarc == 1 and pd.isna(r.first_effective_year):
                v = 1.0
            else:
                v = float(pd.notna(r.first_effective_year) and y >= r.first_effective_year)
            rows.append(dict(state=r.state, year=y, dc_incentive=v, confidence=r.confidence))
    rows += [dict(state="DC", year=y, dc_incentive=0.0, confidence="high") for y in range(2015, 2026)]  # DC: no incentive (NCSL 2026)
    out = pd.DataFrame(rows)
    low = sorted(t[t.confidence == "low"].state)
    log.append(f"dc_incentive: missing for {len(low)} low-confidence states: {low}; in-sample adopters (first effective 2016-2025, not low): "
               f"{sorted(t[(t.confidence != 'low') & t.first_effective_year.between(2016, 2025)].state)}")
    assert len(low) == 16
    out.to_csv(os.path.join(data, "ff11b_dc_incentive.csv"), index=False)


def main(raw, data, logd):
    log = []
    rps(raw, data, log); gen(raw, data, log); iso(raw, data, log); dc_incentive(data, log)
    os.makedirs(logd, exist_ok=True)
    open(os.path.join(logd, "ff11b_build.log"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
