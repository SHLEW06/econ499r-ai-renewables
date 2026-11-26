# Prompt 11b run log (2026-11-26)

Prompt `prompts/11b_followup.md`. Deviations X10-X16 logged in `EXPERIMENTS.md` §15.10 before any 11b model ran. All 11b rows are post hoc. Summary appended to `results/2026-11-25/fang_focus/11_summary.md` under "11b"; notebook `notebooks/11_fang_focus.ipynb` gains an 11b section.

## Steps
1. Saved the prompt; logged X10-X16. The prompt numbered its items X8, X9, ...; those were taken in §15.9, so 11b uses X10 on.
2. **Item 5 first (it changes inputs):** moved `dc_incentives_coded.csv` to `data/hand_coded/` (`logs/2026-11-26/phase2_moves.csv`, SHA-256 recorded). Pointed `build_fang_focus_tables.py` at the new path, and a rebuild of `data/ff_panel.csv` is byte-identical to before. `.gitignore` gains `data/ff*.csv`, like the other derived tables (X16).
3. **Data** (`econ499r_starter/scripts/build_fang_focus_11b.py`, log `logs/2026-11-26/ff11b_build.log`):
   - LBNL RPS/CES targets 2000-2025, same rule as `build_side_tables_nov4.py`; gate exact against `lbnl_rps_targets.csv` for 2015-2025.
   - EIA generation 2000-2025; gate exact against the panel for 2015-2025.
   - ISO assignment from EIA-860 2025 by the X15 capacity rule.
   - `dc_incentive`: low-confidence states missing.
4. **Models** (`code/R/11c_followup.R`): A5/A1/A7 x P1-P3 under ALL-11b, ALL-11b-noD6 and ALL-11b-noD3D6, with lead checks; leave-one-out; RPS 2005-2025; G1, G2, G4, H and F7 with `dc_incentive`.
5. **DML** (`code/python/11_dml.py 2026-11-26 11b`): `dc_incentive` in place of D6; tags prefixed `ff11b_`. Log `logs/2026-11-26/dml_11b.log`.
6. **Exports and figures** (`code/python/11b_exports.py`): `map_data.csv`, `national_trends.csv`, `EXPORTS_README.md`, and figures x10, x12 and x13.

## What changed in the reading
- A5 (EPRI share) is null; Virginia alone moves it by more than 1 SE.
- The RPS control on 2005-2025 does not recover a positive delayed wind effect (delayed part negative).
- New post-hoc signal: DML on the 32-state sample finds a small positive power-index link with renewable energy use (3 of 4 learners, p 0.009-0.03). OLS on the same sample doesn't confirm it.
- With uncertain states removed, tax breaks show a cleaner but still weak first stage for data-center jobs.

## Sample notes
"Keep every state" isn't reachable with the registered controls. NOAA weather has no AK or HI; the 09d drivers have no DC; `dc_incentive` is missing for 16 states. ALL-11b = 32 areas, noD6 = 48, noD3D6 = 50.
