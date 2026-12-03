# CLAUDE.md — Project Conventions for AI Impact on Renewables

## §1 Project Overview

Course: ECON 499R, Emory University, Fall 2026
Team: Shunji Lewandowski (modeling) and Alexander Hendricks (data/finance)
Advisor: Prof. Fohlin
Research question: Testing Zhang et al. (2026) "Blessing or Peril?" on 50 U.S. states, 2015–2025.

Deadlines:
- Steps 1–3 complete: Nov 17
- Draft: Nov 24
- Turn-in: Dec 1

---

## §2 Folder Layout

```
data/raw/<source>/          Raw files — never edit, treat as read-only
data/out/                   Panel build outputs:
                              state_panel_2015_2025.csv
                              W_border_binary.csv, W_inverse_distance_rowstd.csv
                              state_centroids_land.csv
data/                       DATA_AUDIT.md, DATA_INDEX.md, DATA_CATALOG.xlsx
data/receipts/              One .md per source documenting provenance
econ499r_starter/scripts/   Download and build scripts:
                              build_panel.py, ferc_fin.py, sec_fin.py,
                              build_xlsx.py, prelim.py, download_all.py
outputs/                    ECON499R_Master_Data_<date>.xlsx (older workbooks in outputs/old/)
notes/                      Context handoffs, Grijalva transcript, methods memo
literature/                 PDFs
code/R/                     R analysis scripts:
                              load_panel.R (single panel loader, call from all experiments)
docs/<YYYY-MM-DD>/          Dated handoffs per phase
logs/<YYYY-MM-DD>/          Move logs, build logs
results/<YYYY-MM-DD>/       Model outputs (append-only; each row has method tag + status)
notebooks/                  Jupyter notebooks (one per phase)
archive/                    Saved Claude chats
```

---

## §3 Rebuilding the Panel

```bash
python3 econ499r_starter/scripts/build_panel.py data/raw data/out
```

Run from project root. Takes ~30 seconds.
Dependencies: pandas, numpy, openpyxl, pyarrow.

---

## §4 Key Conventions

- **data/raw/ is read-only.** Never edit any file under data/raw/.
- **No invented data.** If a value is missing, leave it as NA and add a reason in the registry.
- **After any data change, rerun `code/python/build_master_workbook.py --date YYYY-MM-DD`** and its companion scripts; commands are in `data/receipts/master_workbook.md`.
- **LibreOffice never saves the final workbook.** It recalculates a copy only; the build adds that copy's cached values and fails on a bad link (`code/python/workbook_finalize.py`, `code/python/check_workbook_links.py`).
- **Deviations from the Methods Memo** must be logged in EXPERIMENTS.md first with a reason, before running.
- **Script argument convention:** positional args only.
  - `build_panel.py <raw_dir> <out_dir>`
  - `ferc_fin.py <pudl_dir> <out_dir>`
- **Dated handoffs** go in `docs/YYYY-MM-DD/`.
- **Move logs** go in `logs/YYYY-MM-DD/phase2_moves.csv` with columns: old_path, new_path, sha256.
- **Models are Phase 4.** Use R 4.6.2 (installed at `/opt/homebrew/bin/R`). Packages: fixest, modelsummary, spdep, splm/SDPDmod, spatialreg, boot, data.table, ggplot2, sf, IRkernel, renv. Single loader: `code/R/load_panel.R`.
- **Results** go in `results/<YYYY-MM-DD>/<experiment>/`. Append-only. Every row carries a parseable method tag and status (ok / FAILED).
- **R drivers** take a required `--date YYYY-MM-DD` argument and fail-fast-check inputs.
- **Use "associated with,"** not "causes," unless the design supports causation.
- **IRkernel status:** to be confirmed (see Phase 4a smoke check). Fallback: Python notebooks that read R result CSVs.

---

## §5 Project state (as of 2026-12-03): FINAL (`v1.1-final`); prompt 13 post hoc tests squashed onto `master` and pushed to `origin/main`

**The project is final as of 2026-12-02 (tag `v1.0-final`).** New models after this date need a new prompt and a new `EXPERIMENTS.md` section, labeled post hoc. What changed in prompt 12 (answer to the external replication review, `docs/reviews/Empirical_Replication_Review.pdf`, local only; `EXPERIMENTS.md` §16; summary `results/2026-12-02/finalize/12_summary.md`):
- **Wording (Part 1):** the SEDS change is described as the move of wind, solar, hydro and geothermal from fossil-fuel-equivalent heat rates (8,767-9,314 Btu/kWh, 2015-2021) to captured energy (3,412 Btu/kWh), shrinking them 61-63% with biomass and biofuels unchanged; the exchange-rate analogy is gone. H3: "The inverse-distance SDM spillover (-0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available; we do not interpret it." Fang verdict: AI series matches Table A1; EPU mean 5.38 vs 6.09 and GDP base year differ; June 2023 SEDS gives 0.0348, about two-thirds of 0.0531. H2: the coupling index is collinear with AI by construction and density is absorbed by identity; H2 is an appendix line.
- **Post hoc checks (Part 2; `code/R/12_finalize.R`):** EPU variants close none of the 0.0183 gap (-24% to +12%); 2012-dollar GDP not run (file not provided). Lagged controls, or dropping GDP and energy price, change no reading (P1-P3 x A5/A1, Fang bridge, H1). Placebo N: pet care 202 (2 suppressed cells), distillery 135 (63 suppressed cells, 6 singleton states dropped by fixest).
- **Reporting (Parts 3-5):** `code/python/12_part3_tables.py` (CIs, BH family sizes, subgroup Ns, SDM beta/theta/rho, IV and Lind-Mehlum details, Georgia arithmetic); explainer rebuilt as `outputs/ECON499R_Explained_2026-12-02.pdf` (969 traced numbers, 0 failed); Fang-focus report as `outputs/ECON499R_FangFocus_Report_2026-12-02.pdf`; Iqbal et al. (2026) and Zhang et al. (2026) cited; Epoch coverage paragraph; Queued Up under limitations.
- **Packaging (Part 6):** `code/python/paper_numbers.py` -> `results/2026-12-02/finalize/paper_numbers.md` (210 rows; rows 1-144 identical to the 11-26 file); README rewritten; data bundle `release/data_bundle_2026-12-02.zip` (goes on Drive).
- **Repo hygiene (Shunji's decision, 2026-12-02: push without rewriting history):** `notes/Grijalva_interview_transcript_2026-10-28.txt` (commits 07673d4 to 0ad12d0) and `econ499r_starter/reference/Methods_Memo.pdf` and `Zhang_et_al_2026.pdf` remain in past commits of the public repo (not in the `v1.0-final` tree). `v1.0-final` pushed and the GitHub release published 2026-12-02. Removing the files later needs a history rewrite and force-push.


**Prompt 13 (2026-12-02, branch `prompt13-final-tests`, squash-merged to `master`; pushed with tag `v1.1-final` on 2026-12-03; post hoc (13), pre-registered in `EXPERIMENTS.md` §17, deviations X13-1 to X13-7).** Answers the Dec 2 investor/Wooldridge audit. Run log `docs/2026-12-02/final-tests-run-log.md`; summary `results/2026-12-02/final_tests/13_summary.md`; figures and explorer exports in `results/2026-12-02/final_tests/{figures,exports}/`; drivers `code/R/13a_fixes.R`, `13d_wooldridge.R`, `13b_final_tests.R`, `13c_advanced.R`, `code/python/13_report.py`; data `econ499r_starter/scripts/build_final_tests_data.py`, `build_f13_epoch_treatment.py` -> `data/f13_*.csv` (gitignored).
- Part 1: `verify.csv` 91/91; Fang used the **composite** EPU (§0 item 10 corrected); EPU aggregation moves col. 6 by at most 0.0031 (`docs/2026-12-02/epu-methods.md`).
- F13-H: audit rows 22/26 and attenuation shares reproduce. Postings keep 13% of within-state variation after year FE + CF (λ at 10% noise 0.25); DC jobs 51% (λ 0.80). Quantile regressions: no finding.
- Findings (q < 0.10 and lead rule): 8 of 299 under the registered rule; **6 after prompt 13b's support rule (X13-5)**, which marks 18 PPML main rows insufficient (geothermal, hydro MW, cancelled MW; 2 findings removed). The one A1 finding (F13-C new planned wind) is not specific to the AI period: pre-2022 placebo +0.99, AI(t-1) x post-2021 -0.227 (p 0.237) (X13-6). Global BH view (X13-7, display): 2 of 194 pass, A2b solar generation +1.11 and A7 (commercial-load index, not AI) wind generation -0.084. A2b also: total generation +0.111 with no change in solar or gas share: more generation, no mix shift. Nov 7 postings -> wind row does not survive state trends (-0.018, p 0.14).
- Prompt 13b (2026-12-02): `prompts/13b_fixes.md`; `EXPERIMENTS.md` §17.11 X13-5 to X13-7 (post hoc, written after seeing results); `code/python/13b_global_bh.py`; `13b_final_tests.R --part C-timing`; paper_numbers rows 574-584. Nasdaq index-level files and the Dec 2 handoff (interview content) moved to gitignored `data/local_only/`; `master` got the branch as one squash commit without them. The Nov 1 handoff (`notes/econ499r_context_handoff_2026-11-01.md`, interview section) was moved to `data/local_only/` in a later commit on master; it remains in past commits and on `origin/main` until a push, and in pushed history regardless.
- F13-G (descriptive): event days reproduce 84/84; the semiconductor loading of Utilities, Electricity and Alternative Electricity changes after Dec 2022 (Chow q < 0.01).
- Not obtained: LBNL Queued Up (403); queue outcomes dropped. fect P1-P3 FAILED (too few pre-periods).
- Wording (Part 5.3) is now in the report builder, notebook and explainer: "cannot detect a state-level association through 2024"; candidates (timing, measurement, absorbed national effect) not ranked; simultaneity and trend paragraphs; NAICS 2022 break and gas-price sample loss under limitations; Georgia "cannot attribute in either direction".
- `paper_numbers.md` rows 211-573 are prompt 13 (rows 1-210 unchanged).

**Framing (from prompt 11 on): a Fang-focused retest.** The paper's headline is that Fang's positive AI -> renewable energy association does not hold up, and that no AI measure shows a robust association with renewables in U.S. states once year effects and timing are handled. Fang's +0.0348 (col. 6, our reproduction) needs **both** no year effects **and** the 2018-2021 window on June 2023 SEDS. On current SEDS the same spec gives -0.019 (p 0.317), and extended to 2018-2024 it gives -0.025 (p 0.048). The Zhang H1-H3 tests (below) are the earlier stage and support the same reading. Present the null and the failed replication as the finding. Don't search for significance. Everything is "associated with".

**Prompt 11 (2026-11-25), pre-registered in `EXPERIMENTS.md` §15.0-15.8; deviations X6-X9 and X17 in §15.9.** Drivers `code/R/11a_step0.R`, `code/R/11b_fang_focus.R`, `code/python/11_dml.py`, `code/python/11_fang_focus_tables.py`; data `econ499r_starter/scripts/build_fang_focus_tables.py` -> `data/ff_panel.csv` (gitignored); results `results/2026-11-25/fang_focus/` (summary `11_summary.md`); notebook `notebooks/11_fang_focus.ipynb`; run log `docs/2026-11-25/fang-focus-run-log.md`; report `outputs/ECON499R_FangFocus_Report_2026-11-25.pdf`.
- Step 0 reproduces all four starting numbers exactly.
- Primary P1-P3 (power index A7 -> wind + solar, ET, gas; all controls, 2018-2024): all null, q = 0.92. Postings give the same result.
- A7 failed validation: it loads on commercial load, not data-center jobs (X7), and correlates 0.16 with EPRI MWh. Describe it as a commercial-load index.
- Why-no-effect families (F1-F7): nothing survives BH plus the lead rule. Pet-care and distillery placebos are significant in the same spec, so shared trends are the main threat. DML (4 learners) and Oster agree with OLS.
- MDE (X17, post hoc, from CIs): P2 0.085, P3 0.14, P1 0.35 per A7 unit. A5 P1 0.036 per pp of EPRI share (about 0.91 log points for VA).

**Prompt 11b (2026-11-26), post hoc, `EXPERIMENTS.md` §15.10 (X10-X16).** Driver `code/R/11c_followup.R`; results `results/2026-11-26/fang_focus/`; log `docs/2026-11-26/fang-focus-11b-run-log.md`; report `outputs/ECON499R_FangFocus_Report_2026-11-26.pdf`.
- A5 (EPRI 2023 data-center share, the only measure that tracks DC power) is null for P1-P3 and only Virginia moves it. It is identified from a single post-period comparison.
- Postings fail the lead rule again: P2 lag -0.090, lead -0.111.
- RPS positive control on 2005-2025: our TWFE specification does not recover the known delayed wind effect (lags 3-5 negative).
- Only signal: DML P2 on 32 states (+0.05 to +0.07, p 0.01-0.03). FD-OLS doesn't confirm it. It is post hoc, a lead, not a finding.
- `dc_incentives_coded.csv` now lives in `data/hand_coded/`. Exports: `map_data.csv`, `national_trends.csv`.

**Numbers for the paper:** `results/2026-12-02/finalize/paper_numbers.md` (built by `code/python/paper_numbers.py`) lists every cited estimate with its source file and row, including the prompt 12 post hoc rows. Cite from there. (`results/2026-11-26/fang_focus/paper_numbers.md` is the earlier 144-row snapshot.)

**Diagnosis of the null:** estimator choice is the least likely reason, because results agree across TWFE, SDM, DML, distributed lags, state trends and divisions. AI proxies are weak: no measure both tracks DC power and varies over time. The design and timing limit what we can see: the build-out is mostly 2023 onward, data end in 2024, leads match lags, placebos trend with renewables, out-of-state procurement isn't captured, and the RPS check fails.

---

### Earlier stage (Nov 2-9): Zhang H1-H3, Fang test, extensions (`EXPERIMENTS.md` §1-§14)

**Phase 4d complete.** H3 spatial analysis: Moran's I, SLX, SDM (SDPDmod), splm cross-check. renew_share shows significant spatial dependence; its spillover is negative and borderline (main spec p = 0.035).

- Phase 2A (audit): done — `data/DATA_AUDIT.md`, `docs/2026-11-01/phase-2a-data-audit.md`
- Phase 2B (build): done — `data/out/state_panel_2015_2025.csv` (561×80), workbook, receipts
- Phase 2C (validate): done — `data/DATA_VALIDATION.md`, `logs/2026-11-02/build/validation/`
- Phase 4a (spec + env): done — `EXPERIMENTS.md`, `code/R/load_panel.R`, `docs/2026-11-02/phase-4a-methods-spec.md`
- Phase 4b (TWFE): done — `code/R/04b_step1_twfe.R`, `notebooks/04b_step1_twfe.ipynb`, `results/2026-11-02/h1/`, `docs/2026-11-02/phase-4b-step1.md`
- Phase 4c (mediation): done — `code/R/04c_step2_mediation.R`, `notebooks/04c_step2_mediation.ipynb`, `results/2026-11-03/h2/`, `docs/2026-11-03/phase-4c-step2.md`
- Phase 4d (spatial): done — `code/R/04d_step3_spatial.R`, `notebooks/04d_step3_spatial.ipynb`, `results/2026-11-03/h3/`, `docs/2026-11-03/phase-4d-step3.md`

**Validation verdict:** 0 red, 3 yellow (co2_per_mwh_t, seds_mmbtu_pc, hma — 2025 gaps only), 17 green.

**R environment:** R 4.6.2 at `/opt/homebrew/bin/R`. All required packages installed (incl. SDPDmod, splm, spdep, sf, maps). See `code/R/load_panel.R`.

**H1 headline results (2026-11-02, ctrl4 baseline = ln_gdp_pc + manuf_share + price_c_kwh + pop_growth):**
- new_renew_mw: **+70.8 MW per unit AI, p = 0.033** (CL) — positive in raw MW, driven by large-grid states; not robust to scaling (per-capacity p=0.616; per-capita p=0.212); LOSO [+54, +87]
- renew_share: −0.0101, p = 0.100 (CL) / p = 0.001 (DK) — negative sign (peril direction); DK sensitivity only (T=11)
- ln_ec, ln_ee: insignificant under CL (p=0.795, p=0.707); ln_ee borderline under DK (p=0.036, sensitivity only)
- Heterogeneity: AI × high_price on renew_share γ₁ = +0.032, p = 0.003 — negative in low-price states (−0.027, p<0.001), null in high-price states (+0.005, p=0.54); exploratory, 1 of 9 tests
- **ctrl4 is the H1 baseline.** ctrl5 (+ tech_share) retained as one sensitivity row only.

**H2 mediation results (2026-11-03, ctrl4, CL — negative for all):**
- tech_share (H2a main): first stage b1 = −0.000157, p = 0.454 — channel fails
- hma (H2a memo): b1 mechanically positive; downstream all non-significant — not supported
- ln_ea (H2b): first stage b1 = −0.003, p = 0.296 — ln_gdp_pc absorbs AI→EA (within-state r=0.943); channel fails
- All 9 Sobel p-values: 0.322–0.991; all 9 bootstrap CIs span zero
- share_mediated not meaningful: a1 not significantly different from zero for primary outcomes

**H3 spatial results (2026-11-03, main spec = SDM, LYtrans=FALSE, invdist-50; `results/2026-11-03/h3_mainspec/`; plug-in impacts):**
- Moran's I renew_share: I=0.094–0.157, p≤0.002 all years — significant positive clustering, rising over time
- Residual Moran's I after two-way FE: I=0.02–0.11, p<0.05 in 10 of 11 years — clustered-by-state SEs may be too small
- SLX renew_share: b1=−0.014(p=0.014), θ1=−0.055(p=0.117), total=−0.069(p=0.068)
- SDM renew_share: ρ=0.617, direct=−0.0155(p<0.001), indirect=−0.1613(p=0.035), total=−0.1768(p=0.026)
- SDM renew_share check (LYtrans=TRUE, demn=FALSE): ρ=0.776, indirect=−0.244(p=0.058), total=−0.261(p=0.049)
- SDM ln_ec/ln_ee: indirect CIs span zero. LYtrans=TRUE gives ρ>1 because its one-step bias formula overshoots
- Main-spec rule: LYtrans=TRUE with demn=TRUE gives ρ=1.406 for renew_share, so LYtrans=FALSE is main for all three (`EXPERIMENTS.md` §0 item 15)
- W·AI within-state SD after FE: 0.086 (invdist-50) vs 0.248 (border-48). Indirect per one SD: −1.4 vs −1.1 percentage points
- splm cross-check: b1 and θ1 match SDPDm LYtrans=FALSE to 5 d.p. — passes
- **Earlier H3 verdict, before the spillover placebo; replaced by the readings below (main spec: SDM, LYtrans=FALSE, invdist-50):** borderline: the renew_share spillover is negative (indirect −0.161) with p = 0.035 in the main spec, and p between about 0.03 and 0.09 across the other SDM versions and border W; in the SLX, θ1 has p about 0.11–0.12 and the total has p about 0.06–0.07. No spillover for ln_ec or ln_ee in the main spec.

**Phase 4e robustness done (2026-11-04):** gate, A1-A8, P1, P2, RPS control, all-ownership AI, Gavins Point row and spillover placebo (`code/R/04e_robustness.R`, `code/R/04e2_spillover_placebo.R`, `results/2026-11-04/`, `notebooks/04e_robustness_stretch.ipynb`, `docs/2026-11-04/phase-4e-robustness-stretch.md`).

**Readings (team, 2026-11-04; these override the H1 and H3 wording above):**
- **renew_share:** next year's AI predicts this year's share (p = 0.006), and with both in one model the lag is about zero. Describe the negative association as reflecting where and when data-center jobs grow (reverse timing or selection), not AI lowering the renewable share.
- **new_renew_mw:** positive in raw MW, not robust to scaling, and its lead is also positive. With both in one model, neither is significant. Same caution.
- **H3 (wording replaced 2026-12-02, prompt 12):** The inverse-distance SDM spillover (-0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available; we do not interpret it. The border-weight SLX lead (-0.0406, p 0.027; 48 states, 2015-2023) is a different W and window; the inverse-distance SLX timing rows have past p 0.760, future p 0.868. H3 is not supported.
- **RPS control and all-ownership AI:** they change no result. Holding Gavins Point in NE doesn't either.

**Fang test done (2026-11-04):** `code/R/04h_fang_test.R`, `results/2026-11-04/fang/`, `notebooks/04h_fang_test.ipynb`. Fang's +0.053 doesn't reproduce on current SEDS (-0.019, p = 0.317). EIA's Oct 2023 change to how SEDS counts wind, solar, hydro and geothermal (https://www.eia.gov/state/seds/seds-change/index.php) explains the sign (approx. old basis: +0.022 to +0.034; k = 2.3-2.9 is our approximation), not the full size. (Superseded: the year-by-year rebuild gives 0.0137 and accounts for 61% of the current-to-June-2023 gap; see §16 and the explainer section 5.1.) Final spec: postings -0.048 (p = 0.109), data-center jobs -0.057 (p = 0.208). Data-center jobs are the more reliable extension measure.

**Stretch and Georgia (2026-11-04):** shift-share IV uninformative (KP F = 2.81); no broadband or R&D interaction significant; Hansen not run (`results/2026-11-04/stretch/`). Georgia solar at 24% on IEA Stated Policies: $37.06/MWh in 2035, range $14.51-$50.40; not forecasts of ours (`results/2026-11-04/georgia_solar/`).

**Data corrections (2026-11-04):** `dc_wages_usd` is blank where suppressed (only change in the panel; SDM and other results stand). D23, receipts and C.6 corrected. See `data/receipts/README.md`.

**Finish run complete (2026-11-04; `docs/2026-11-04/finish-run-log.md`):** results pack, master workbook (`outputs/ECON499R_Master_Data_2026-11-04.xlsx`, Variable Finder from `data/variable_registry.csv`), project summary, results report (`outputs/ECON499R_Results_2026-11-04.pdf`), clean GitHub copy (`release/github/`; not pushed; see `CHECKLIST.md`) and team package (`release/results_and_data_2026-11-04.zip`). The Hansen threshold is dropped (`EXPERIMENTS.md` §0 item 30). Full-sample t-3 lags are dropped (`EXPERIMENTS.md` §0 item 14).

**Fixes before push (2026-11-04; `docs/2026-11-04/fixes-before-push.md`):** exploratory SLX note in findings; new `fig_h1_coefficients.png`; citations for Georgia commitments (Q2 2026 report, PDF p. 8), EIA's SEDS notice and IEA WEO tables; net-producer definitions (`code/R/04h2_fang_net_producer.R`); NOAA weather check on ln_ec (AI -0.0021, p = 0.711).

**Workbook links fix (2026-11-04; `docs/2026-11-04/workbook-links-fix.md`):** internal links are now true internal links, receipt links go to the private GitHub repo, and a Receipts tab covers offline use. No data changed. The repo's only collaborator is SHLEW06, so others need access for GitHub links.

**Repo polish (2026-12-03):** README gains prompt 13, a corrected run order (`04b_step1_twfe.R` must run before `04b_step1_twfe_ctrl4.R`) and an Auditing table; rerun checks: `verify_data.py` PASS 341/341, `11a_step0.R` STEP0 OK, `paper_numbers.py` rebuild identical (584 rows), H1 rerun identical, link check 0 bad. Fang-ladder figure caption now cites rows 145/150 (the CI rows). Duplicate `Claude outputs/` removed.

**Next step (as of 2026-12-02):** write the final paper in our own words from `results/2026-12-02/finalize/paper_numbers.md`, `11_summary.md` and `12_summary.md`; Georgia case box (Q1-Q2 2026 large-load reports are in `data/raw/georgia/`; Q1-Q4 2024 still need a browser download); confirm Grijalva consent before quoting; fill in the hours tracker and lab notebook for weeks 9-13. The RPS wording fix is now carried into the 11 notebook and both report builders (2026-12-02).

---

## §6 Known Issues and Measurement Caveats

- **NAICS 518210 scope:** counts all data processing and hosting, not AI data centers specifically. Georgia ranks 2nd (above Virginia), which is suspicious and likely reflects colocation/cloud hosting, not AI compute.
- **AI measure is private only:** "private data-center jobs per 1,000 workers." Government 518210 rows exist (largest shares: NM 24.6%, MN 10.3%, PA 9.4%, OH 6.0%) and are left out by team decision; `EXPERIMENTS.md` §0 item 24.
- **Within-state AI variation is small:** SD of ai_dc_per1000 is approximately 0.57 per 1,000 workers. Coefficient estimates will be imprecise.
- **CO2 and SEDS data end in 2024:** year 2025 produces 51 NA rows in the panel (one per state).
- **Suppressed 518210 counts (2025):** AK, ND, SD, WY have suppressed BLS data — 4 NA rows for dc_jobs and ai_dc_per1000.
- **Border W matrix (W_border_binary.csv)** excludes AK and HI — neither has contiguous neighbors in the 48-state graph.
- **ln_ee and ln_gdp_pc use real (chained 2017) GDP.** The memo says "State GDP in $" without specifying. Real preferred; corr(real, nominal) = 0.98 under two-way FE.
- **`new_renew_mw` has one known artifact:** Gavins Point (132.3 MW hydro) moves between NE and SD in EIA's file, giving false changes in 2016 and 2018. The panel keeps EIA's data as published (team decision); a labeled row holding it in NE changes nothing (71.0 vs 70.8 MW). The NE and NM 2017 blank-fuel rows are natural gas and don't affect it.
- **Renewable share is utility-scale only.** Rooftop solar appears in retail sales but not in EIA state generation file.
- **GitHub history:** `econ499r_starter/reference/Methods_Memo.pdf`, `Zhang_et_al_2026.pdf` and the Grijalva transcript were untracked but are still in past commits; on 2026-12-02 Shunji chose to push without rewriting history (see §5).

---

## §7 Data Status

See `data/DATA_VALIDATION.md` ("New data, Nov 4") and `data/receipts/README.md`.

| Item | Status | Used for |
|------|--------|------------|
| LBNL RPS/CES (label: "LBNL current RPS/CES schedule") | **Done** — `data/lbnl_rps_targets.csv` | Step 4 RPS control |
| NSF R&D by state (National Patterns Table 10, 2017-2023) | **Done** — `data/nsf_state_rd.csv` | Stretch moderator |
| Epoch data centers | **Done** — `data/epoch_ai_campuses_by_state.csv`. Context and Georgia box only, not a model variable | Georgia box |
| ACS broadband (S2801) | **Done** — `data/acs_broadband.csv`. B1 uses 2016-2024, without 2015 and 2020 | Stretch moderator |
| State EPU | **Done** — `data/epu_state_annual.csv` | Stretch moderator |
| OWID/IRENA solar, LBNL Utility-Scale Solar | **Done** | Phase 4f |
| Fang test data (AI Index postings, SEDS renewables, TETCD, NCSES) | **Done** — `data/fang_panel.csv`; `data/receipts/ai_index.md` | Fang test |
| NOAA HDD/CDD | **Done** — `data/noaa_degree_days.csv`, 48 states. Not in the panel; one check only (`code/R/04e4_weather_check.R`) | Weather check on ln_ec |
| Q1-Q4 2024 large-load reports (Docket 55378) | **Pending** — PSC document list returns 404 to scripts; browser download needed | Georgia case box |
| SEC company facts | Optional — sec_fin.py + SEC_USER_AGENT env var | Finance channel |
