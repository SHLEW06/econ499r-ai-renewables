# Prompt 11 run log: Fang-focused retest (2026-11-25)

Prompt: `prompts/11_fang_focus.md`. Pre-registration: `EXPERIMENTS.md` §15 (commits e406075 for §15.0, eacb4e5 for §15.1-15.8; §15.9 deviations added during the run). Notebook `notebooks/11_fang_focus.ipynb`; summary `results/2026-11-25/fang_focus/11_summary.md`.

## Order of work
1. **Step 0** (`code/R/11a_step0.R`): the four starting numbers reproduce exactly (0.0348 / 0.057; -0.0188 / 0.317; -0.0419 / 0.121; 0.298 / 0.003). Predictions written and committed before any other model.
2. **Sources** (`econ499r_starter/scripts/download_fang_focus_sources.py`, lines in `SOURCES.md`):
   - EIA-860 annual 2018-2024 (`data/raw/eia860/`), NOAA nClimDiv PDSI (`data/raw/noaa_pdsi/`), EIA gas price to electric power by state (`data/raw/eia_ng/`).
   - EPRI *Powering Intelligence* (2024) PDF (`data/raw/epri/`); Table A1 parsed from PDF text (44 states; AK, AR, DE, MS, VT, WV, DC not listed, left missing).
   - PNNL IM3 Data Center Atlas GeoPackage from PNNL's public GitHub repo (commit 74ab37d), because the OSTI/MSD-LIVE record serves only a placeholder file (`data/raw/pnnl_im3/`).
   - Anthropic Economic Index state AUI via the public connector (`data/raw/anthropic_econ_index/`); the public data carry only the latest period (Apr-May 2026), not 2025.
   - Census BTOS: existing `AI_Core_Questions.xlsx`, periods 2023 P19 to 2025 P20 (before the late-2025 wording change).
   - D6 hand-coded `data/raw/dc_incentives/dc_incentives_coded.csv`: which states have an exemption from JLARC Report 598 (2024) Appendix E map (PDF p. 133); years from official statute pages where readable (ID, LA, MI, MO, WI, AZ, NV, MN, OH, VA), official agency pages (CT DRS, PA DOR, MD bill page, AR DFA), and otherwise flagged `low`. JLARC and Good Jobs First PDFs saved for provenance.
3. **Unreachable / not run:**
   - D5 (governor party, trifectas): NCSL needs a login, Ballotpedia refuses scripts, Wikipedia tables encode party in colours. Dropped.
   - Y7 Queued Up: no hand-downloaded file.
   - LBNL pre-2015 RPS targets: layout not parsed (X6).
   - NREL: not needed; 09d resource measures reused.
4. **Pre-registration** of §15.1-15.8, then the build (`econ499r_starter/scripts/build_fang_focus_tables.py` -> `data/ff_panel.csv`, `data/ff_validation_2023.csv`, `data/ff_epri_2023.csv`; log `logs/2026-11-25/ff_build.log`).
5. **Models** (`code/R/11b_fang_focus.R`): first run, then X7 (A7 sign flipped after seeing loadings) and X9 (leave-one-state-out, post hoc), then G5 ladder rows. Registered-sign results kept in `ff_results_A7registeredsign.csv`.
6. **DML** (`code/python/11_dml.py`, DoubleML 0.11.4 installed with pip for this run; `xlrd` installed to read EIA's .xls).
7. **Tables, figures, notebook** (`code/python/11_fang_focus_tables.py`, `code/python/11_build_notebook.py`).

## Deviations (full text in EXPERIMENTS §15.9)
- **X6:** positive control limited to 2020-2025.
- **X7 (post hoc):** A7 sign rule changed so the index rises with commercial load. Only signs change.
- **X8 (post hoc):** EPRI share added as a validation benchmark.
- **X9 (post hoc):** leave-one-state-out diagnostic for P1-P3.

## Data notes
- The gas price to power plants (D4) is reported for only 24-38 of 51 areas a year. With D3 (48 states) and the 09d drivers (no DC), the all-controls sample is 33 areas, 2018-2024, N = 204.
- Delayed coal retirements are rare in EIA-860 vintages (21 generator-events 2018-2025; 9 of them in 2025).
- Battery MW for 2015-2016 is rebuilt from the 2017 vintage.
- R prints `integer64` warnings when reading the QCEW placebo files (bit64 not installed). The employment column used is unaffected: Step 0's pet-care number reproduces exactly.
