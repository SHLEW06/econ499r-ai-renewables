# Receipt: prompt 13 Part 2 derived data (items 2.2-2.6)

Built 2026-12-02 by `econ499r_starter/scripts/build_final_tests_data.py data/raw data` (positional arguments). Build log: `data/f13_build_log.csv`. All outputs are derived tables (gitignored as `data/f13_*.csv`, rebuilt by the script). Nothing under `data/raw/` is written. Missing stays NA.

## 2.2 Postings consistency (`data/f13_postings_editions.csv`)
- **Check:** which editions in `data/raw/aiindex/` report several years by state.
  - 2022 edition, sheet "AI Job Postings by State": 2019, 2020, 2021 for all 51 areas. This is already the single-edition block used for 2019-2021 in the stitched series.
  - 2023-2026 editions, figures 4.1.10 / 4.2.11 / 4.2.12 / 4.4.12: share of U.S. AI postings by year, 2010 to the edition's year, **for four states only** (CA, NY, TX, WA).
  - No edition gives several years by state for all states after 2021.
- **Within-edition series built:** the 2026 edition's Fig. 4.4.12 shares (2010-2025, four states), compared with the stitched `share_pct` for 2018-2025.
- **Result:** correlation of year-to-year share changes, within-edition vs stitched: 0.811 (28 state-year changes). Mean absolute level gap 0.31 percentage points of U.S. share. So for the four largest states the stitched series tracks the single-edition series reasonably, but a fifth of the change variance differs. The comparison cannot be made for the other 47 areas, so no within-edition postings variable enters the models.

## 2.3 Division gas price (`data/f13_gasprice_fixed.csv`)
- **Source:** gas price to electric power, $/Mcf, EIA `NG_PRI_SUM_A_EPG0_PEU` (as `gasprice_power_usd_mcf` in `data/ff_panel.csv`; receipt in `data/receipts/drivers_sources.md` / prompt 11).
- **Rule:** census-division × year simple mean over the states that report; used only where the state value is withheld; `gasprice_derived` = 1 flags those cells. `lnGasP_fix` = ln of the result.
- **Coverage 2018-2024:** 211 state values, 146 division fills, 0 still missing. Withheld in every year: AR, CO, DC, DE, HI, KY, ME, MN, MO, MS, MT, NH, OK, OR, VT, WA, WY (17, as the audit found).
- **Caveat:** a derived value is not that state's price; it is a regional proxy. It is a constructed control, not imputed outcome data, and flagged.

## 2.4 Capacity added by fuel and batteries (`data/f13_capacity_added.csv`)
- **Source:** EIA-860M, September 2026 (`data/eia/eia_generators_sep2026.xlsx`, sheets Operating and Retired). 50 states + DC; Puerto Rico sheets excluded.
- **MW added** = nameplate MW of units by Operating Year, summing the Operating sheet **and** the Retired sheet (units that came online and later retired; the Operating sheet alone misses them: 602 MW of 2015-2026 vintage). Operating-sheet-only sums are kept beside it for solar, wind, battery, gas.
- **Fuel:** Energy Source Code SUN = solar; WND = wind; MWH or prime mover BA = battery; NG = gas; WAT with prime mover HY = hydro (pumped storage excluded); GEO = geothermal; AB, BLQ, OBG, OBL, OBS, WDL, WDS, LFG, MSB = biomass; coal codes = coal.
- **Per 1,000 MW of 2015 capacity:** divided by the state's 2015 total nameplate capacity (`cap_total_mw`, panel).
- **Cumulative battery MW** in operation at the end of year y = Operating units with operating year ≤ y + Retired units with operating year ≤ y and retirement year > y. Cross-check with the EIA-860 annual operable battery MW in `ff_panel.csv` (`battery_mw`): correlation 1.000 over 561 state-years.
- **Check:** U.S. solar added 2022 = 11,301.5 MW, 2025 = 29,709.2 MW; battery 2022 = 4,307.0 MW, 2025 = 16,372.5 MW; equal to the audit's `capacity_additions_eia860m_sep2026.csv`. 2026 is January-September only.

## 2.5 Planned capacity (`data/f13_planned_current.csv`, `data/f13_planned_monthly.csv`)
- **Current file:** Planned sheet of the September 2026 EIA-860M, by state × fuel × Planned Operation Year.
- **Archive:** see `data/receipts/f13_eia860m.md`.

## 2.6 Energy as a whole (`data/f13_energy_outcomes.csv`)
Assembled from `data/extend_outcomes.csv` (prompt 09; receipt `extend_outcomes.md`) and `data/out/state_panel_2015_2025.csv`: ln total sales per person, ln commercial sales per person, ln total generation, ln gas generation, ln coal generation, gas and coal shares of generation, retail prices by sector (residential, commercial and industrial from EIA-861; average from the panel), power-sector CO2 (ln), net imports ((retail sales − in-state generation) / retail sales). 51 areas × 2015-2025; SEDS-free, so 2025 exists where EIA reports it (CO2 ends 2024).
