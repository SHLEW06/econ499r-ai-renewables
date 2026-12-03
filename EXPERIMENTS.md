# EXPERIMENTS.md — Spec and Divergence Register

Phase 4 spec for ECON 499R: AI Impact on Renewables.  
Derived from methods-review.md §5. Every deviation from the Methods Memo is registered in §0 before being implemented. Never run a deviation without logging it here first.

---

## §0 Divergence Register

All 11 items from methods-review.md §4. Items 1–11 correspond to the numbered list there.

| # | What the Memo says | What we run | Why | Status |
|---|---|---|---|---|
| 1 | Report theta (W·AI coefficient) as the spillover for H3 | Report direct, indirect, and total impacts via LeSage/Pace (2009) decomposition using `spatialreg::impacts()` | theta alone is not the spillover when rho ≠ 0; the partial derivative matrix is the correct estimand | **Adopted** |
| 2 | H2a mediator = HMA (coupling index built from AI × tech_share) | Main: M = tech_share. Keep HMA as memo version, label its first-stage as uninformative | HMA is a function of AI, so regressing HMA on AI is positive by construction; tech_share tests H2a without the mechanical correlation | **Adopted** |
| 3 | No quadratic AI term; linear specification throughout | Add AI² as the main nonlinearity test (Melguizo et al. 2026); keep Hansen threshold as stretch only | Kuznets-type nonlinearity is theoretically plausible; turning point −b1/(2·b2) with delta-method SE and Lind-Mehlum test | **Adopted** |
| 4 | Electricity price included as control in core model | Run Step 1 with and without price control; report both columns side-by-side | Data-center demand can raise prices, so price may absorb part of the AI effect (bad control problem) | **Adopted** |
| 5 | Heterogeneity by subgroup (Fang: separate regressions) | Heterogeneity by interaction inside the two-way FE model: AI × net_exporter, AI × high_price, AI × south | Interaction-in-one-model is valid; separate regressions inflate type-I error and cannot test whether the difference is significant | **Adopted** |
| 6 | Core outcomes: ln_ec, ln_ee, renew_share only | Add solar_share, wind_share, new_renew_mw, co2_per_mwh_t (through 2024), coal_share as falsification | Solar largest in Fang; coal falsification check from Melguizo; all data already in panel | **Adopted** |
| 7 | No dynamics specification | Distributed lags AI t−1, t−2, t−3 and their sum; 2015-to-2025 long difference. Needs QCEW 2012–2013 for full t−3 | Short-run null / long-run positive is theoretically motivated (Zhao et al. 2024) | **Adopted in part; full-sample t−3 dropped (item 14)** |
| 8 | No comment on efficiency vs consumption sign expectation | Add one paragraph in §H1 core and in the results handoff explaining why both can hold or why efficiency may fall where AI grows | Wording only, no new code; prevents a misread of "efficiency increases" when data centers sit in the numerator of the ratio | **Adopted (wording)** |
| 9 | H2b reports ln_ea mediation straightforwardly | Keep as memo version but include a caveat: EA is nearly redundant under state FE because land area is constant | Within-state EA variation = nonfarm GDP variation, which ln_gdp_pc and pop_growth already capture | **Adopted (caveat note)** |
| 10 | No state EPU moderator | AI × EPU-S (Baker-Davis-Levy 2022) as a stretch moderator; mean-center before interacting | Fang et al. 2025 control for EPU (the composite index: their §4.1.3 names the composite "EPU", and their column 6 uses it; corrected 2026-12-02, prompt 13 Part 1.2, which replaced an earlier note saying EPU-S); confirms generalizability of AI-renewable link across political-economy conditions | **Stretch — data ready (`data/epu_state_annual.csv`)** |
| 11 | Georgia solar learning curve not in memo | Add Georgia solar cost projection to 2035 (Bolinger 2022 method); LR = 24% central; fan of 12/19/24/45% × 3 capacity paths | Answers "future of renewables" for Georgia case box; learning curves are correlations, not causal | **Adopted (Phase 4f)** |
| 12 | Core H1 model: 4 controls (ln_gdp_pc, manuf_share, price_c_kwh, pop_growth) | Add tech_share as 5th control (ctrl5) was considered but **rejected**: tech_share is the H2a mediator (Baron-Kenny M). Controlling for it in H1 removes the AI→tech_share→outcome pathway and a₁ no longer captures the total effect (bad control problem). Actual first-stage: tech_share on lagged AI b=−0.0165, p=0.43 — the claimed positive correlation does not hold. ctrl4 is the H1 baseline. ctrl5 retained as one labeled sensitivity row only. | **Rejected** |
| 13 | H2a/H2b method tags used ctrl5 | Tags corrected to ctrl4 in 04c_step2_mediation.R and EXPERIMENTS.md §6/§7. ctrl4 = H1 baseline; using ctrl5 in mediation would be circular when M=tech_share and inconsistent across mediators. | **Adopted (Phase 4c, 2026-11-03)** |
| 14 | Item 7 plans distributed lags t−1 to t−3 on the full sample | Full-sample t-3 lags not run (would need QCEW 2012-2013). The 4b long difference and 2017-2025 distributed lags cover short vs long run. | Team decision 2026-11-03: the extra QCEW years are not worth the cost, because 2017-2025 lags are possible with the existing 2014-2025 data | **Adopted 2026-11-03. 4b ran only t-1 and the long difference (`results/2026-11-02/h1/dynamics.csv`); the 2017-2025 distributed lags are approved for 4e as check P1, reporting the sum of the three lags with its SE.** |
| 15 | H3 tested with an SDM; no estimator named. 4d used LYtrans=TRUE as main on renew_share and LYtrans=FALSE as fallback for ln_ec, ln_ee | One estimator for all three outcomes. (a) Try SDPDm LYtrans=TRUE, demn=TRUE on invdist-50; if ρ is inside (−4.74, 1) for all three outcomes, that is the main spec. (b) Otherwise LYtrans=FALSE is the main spec for all three, with renew_share LYtrans=TRUE kept as a labeled check | A verdict should not mix estimators across outcomes | **Adopted 2026-11-03. Outcome: (b); ρ = 1.406 for renew_share under (a)** |
| 16 | Not specified | Impact point estimates are plug-in values at the estimated ρ, b1, θ1. Simulation draws are used only for SEs and CIs | `impactsSDPDm` reports means of draws; impacts are nonlinear in ρ, so the mean differs from the plug-in value (renew_share main total: −0.269 vs −0.261) | **Adopted 2026-11-03** |
| 17 | Not specified | A8: Conley SEs from state centroids at 500 and 1,000 km on the core outcomes and new_renew_mw. Labeled a check | Residual Moran's I is significant in 10 of 11 years after two-way FE, so clustered-by-state SEs may be too small | **Adopted 2026-11-03 (check only)** |
| 18 | "RPS" control, form unspecified | Target percent by state-year. States with no mandatory RPS/CES = 0. Voluntary goals = 0 with a flag column. Use the target in force each year under the law at that time if the file allows it; if it only has today's schedules, say so in the receipt and notebook | Dropping non-mandate states would lose them from the regression; later laws raised many targets, so current schedules overstate past targets | **Superseded 2026-11-04 by item 21** |
| 19 | Long difference (item 7) | P2: rerun with ΔAI 2014→2024, N = 50. 4b's rows stay in place, labeled as the version with the bug | Both 4b scripts labeled ΔAI 2014→2024 but used the 2025 value, which dropped AK, ND, SD, WY (N = 46). They also labeled classical SEs as HC0 | **Adopted 2026-11-03** |
| 21 | "RPS" control, form unspecified (replaces item 18's coding rules) | Main: `target_pct`, the larger of the RPS and CES targets each year, from LBNL's June 2026 file. Label: **"LBNL current RPS/CES schedule."** States with no entry = 0. Voluntary goals not coded; those states are 0. Checks: `rps_target_pct` (RPS only); the June 2023 edition's values, all of 2015-2025 and separately 2015-2023; main version without NY. Flag the 3 obligation conflicts (MT 2020; NY 2015, 2016) in the notebook | LBNL's Target Achievement file has no target levels, and LBNL revises past years between editions, so the file can't show what earlier law required. The larger-of rule avoids double counting. NY's series breaks in 2018 | **Adopted 2026-11-04 (team decision)** |
| 22 | Moderators, stretch goal B1: broadband, "years available" | Use S2801 for 2016-2024, without 2015 and without 2020 | Census changed the internet question in 2016; there's no 2020 1-year release | **Adopted 2026-11-04 (team decision)** |
| 23 | Not in memo; `CLAUDE.md` listed degree days as an optional control | NOAA degree days not done, and no substitute | NCEI unreachable on 2026-11-04; CPC is a different product | **Superseded 2026-11-04 by item 31** |
| 24 | Memo p. 4: AI is employment in NAICS 518210; ownership not stated | Main: private rows only (own_code 5), over all covered jobs. Name: **"private data-center jobs per 1,000 workers."** Check: private + published government jobs (own_code 1, 2, 3), one labeled 4e row | Government rows exist in every year, contrary to the original D23, so private-only is a choice. Keeps the main measure on commercial hosting. It also avoids a coverage break: published government rows jump from 5 in 2021 to 16 in 2022 as suppressed rows fall from 25 to 13 | **Adopted 2026-11-04 (team decision)** |
| 25 | Memo pp. 9, 11: population from Census county data 2020-2025 and BEA 1969-2024; "population growth (Census)" | BEA SAINC1 line 2 for every year | One series with no splice. BEA's footnote gives Census midyear estimates as its source; all 3 cells the audit sampled match the newest Census series exactly | **Documented 2026-11-04** |
| 26 | Memo p. 11: Census 2010 state area file (Georgia 57,513 sq mi) | Sum of 2020 Gazetteer county land areas (Georgia 57,716.96 sq mi, +0.35%) | Same file supplies the centroids. Land area doesn't change over time, so state FE absorb the difference in `ln_ea` | **Documented 2026-11-04** |
| 27 | Memo p. 11: Census TIGER state boundary file for spatial weights | Centroids: land-weighted average of 2020 Gazetteer county points. Border W: 2023 county adjacency file | Built from files already downloaded. Effect on W against TIGER centroids not measured | **Documented 2026-11-04** |
| 28 | H3 tested only on W·AI(t−1) | Spillover placebo, invdist-50 (main) and border-48 (check), SLX (clustered) and SDM (LYtrans=FALSE main spec), all core outcomes. Versions: (a) AI(t−1), W·AI(t−1) on the same sample; (b) AI(t+1), W·AI(t+1); (c) AI(t−1), W·AI(t+1); (d) AI(t−1), W·AI(t−1), W·AI(t+1); (e) version (d) plus own AI(t+1). 2015-2023, N = 450 (432 on border-48) | The own-AI placebo fails for renew_share, and the spillover uses the same timing. W·AI(t+1) in 2024 would need 2025 AI for AK, ND, SD and WY, which BLS suppresses, and inverse-distance W gives every state weight on them, so 2024 is dropped to keep the panel balanced | **Adopted 2026-11-04 (team decision)** |
| 29 | Not specified | One labeled new_renew_mw row with Gavins Point (132.3 MW hydro) held in NE in every year. The panel keeps EIA's data as published | EIA's state file counts the plant in SD in 2016-2017, giving false changes in NE and SD in 2016 and 2018 | **Adopted 2026-11-04 (team decision)** |
| 30 | Hansen threshold as a stretch goal | Dropped. Stretch order: the Fang test, then shift-share IV, then broadband and R&D moderation | The placebo makes reverse timing the main question, which the IV addresses. The AI² model in 4b already covers nonlinearity | **Adopted 2026-11-04 (team decision)** |
| 31 | Not in memo; item 23 left degree days out because NCEI was unreachable | One labeled check: `ln_ec` on AI(t-1), ctrl4, two-way FE, clustered by state, plus annual HDD and CDD (thousands of degree days), 48 contiguous states, 2015-2025. Beside it: the same 48 states without weather, so a change can be read apart from dropping AK and HI. `code/R/04e4_weather_check.R` | NCEI answered on 2026-11-04 and the team asked for one check, reported whatever it shows. Replaces item 23's "not done". Source is nClimDiv's statewide files (`climdiv-hddcst`, `climdiv-cddcst`), not the CPC files item 23 rejected. Not added to the panel or to the baseline | **Adopted 2026-11-04 (team decision, logged before running)** |

---

### Winsorization clarification (Phase 4b, 2026-11-02)

§1 specifies winsorize "outcomes (ln_ec, ln_ee, renew_share) and AI." load_panel.R extends this to all extras outcomes: solar_share, wind_share, new_renew_mw, co2_per_mwh_t, fossil_to_renew, seds_mmbtu_pc. This is an application of the same 1/99 pooled policy to the additional outcomes in §2 — consistent with the spirit of §1. **Adopted (extension).**

### Data-section confirmations (from Phase 2C, 2026-11-02)

These are confirmed choices embedded in the panel, not model deviations.

| Decision | Choice | Evidence |
|---|---|---|
| GDP in ln_ee and ln_gdp_pc | Real chained-2017 (BEA SAGDP9) | corr(real, nominal) = 0.976 under two-way FE; real removes inflation |
| AI numerator | Private 518210 only (own_code=5, agglvl=58): "private data-center jobs per 1,000 workers" | Team choice (§0 item 24). **Corrected 2026-11-04:** government rows do exist at state level |
| Fossil includes Other Gases | Yes | 0.34% of fossil; matches EIA source structure |
| Renewable = utility-scale only | Yes | Rooftop not in EIA state generation file |
| NE and NM 2017 blank-fuel capacity | Not reassigned | Natural gas per EIA-860 2017 (Rokeby 2-3; Hobbs CHW-T), so not renewable. `data/receipts/eia_state.md` |
| Gavins Point in `new_renew_mw` | Left as EIA publishes it (team decision; §0 item 29) | 132.3 MW hydro moves between NE and SD: false changes in 2016 and 2018. Holding it in NE changes nothing (71.0 vs 70.8 MW) |
| Validation verdict | 0 red, 3 yellow, 17 green | Full detail: data/DATA_VALIDATION.md |

---

## §1 H1 Core

**Question:** Is AI data-center concentration associated with state-level electricity consumption, energy efficiency, and renewable share?

**Equation:**
$$Y_{it} = \alpha_1 \, \text{AI}_{i,t-1} + \beta X_{it} + \mu_i + \lambda_t + \varepsilon_{it}$$

| Term | Column(s) |
|---|---|
| $Y_{it}$ | ln_ec, ln_ee, renew_share (separate regressions) |
| $\text{AI}_{i,t-1}$ | ai_dc_per1000_lag1 |
| $X_{it}$ | ln_gdp_pc, manuf_share, price_c_kwh, pop_growth (ctrl4 — baseline) |
| $\mu_i$ | state FE |
| $\lambda_t$ | year FE |

**Sample:** 50 states (DC dropped via is_dc==0), 2015–2025; N = 550 for lagged sample.  
**Fixed effects:** two-way (state + year).  
**SEs:** clustered by state (baseline); Driscoll-Kraay SEs reported alongside.  
**Winsorizing:** outcomes (ln_ec, ln_ee, renew_share) and AI at 1st/99th percentile over pooled 2015–2025 sample.  
**Price control variant:** run with and without price_c_kwh; report two columns.  
**Support rule:** $\hat{\alpha}_1 > 0$ for renew_share (AI raises renewable share). For ln_ec, sign could go either way; for ln_ee, explain that efficiency can rise or fall depending on whether GDP growth outpaces the load increase from data centers.  
**Output path:** `results/<date>/h1_core/`  
**Method tags:** `h1_twfe_ai518210_lag1_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4 = baseline); ctrl5 retained as one labeled sensitivity row.  
**Status:** Memo (adapted) — **COMPLETE 2026-11-02**

**Results (2026-11-02, ctrl4, CL — baseline):**

| Outcome | b | SE | p (CL) | p (DK) | N | Verdict |
|---|---|---|---|---|---|---|
| ln_ec | −0.0016 | 0.0060 | 0.795 | 0.246 | 550 | Does not support H1 |
| ln_ee | +0.0022 | 0.0058 | 0.707 | **0.036** | 550 | Does not support under CL; supports under DK (sensitivity only, T=11) |
| renew_share | −0.0101 | 0.0061 | 0.100 | **0.001** | 550 | Negative (peril direction); borderline CL, significant DK (sensitivity only) |

DK results are sensitivity checks only — with T=11, Bartlett lag ≈ 2, too short to fully capture serial correlation.

---

## §2 H1 Extras

**Question:** Does the AI association extend to solar and wind separately, new renewable capacity additions, CO2 intensity, and coal share (falsification)?

Same equation as §1 with additional outcomes.

| Outcome | Column | Support rule | Coverage |
|---|---|---|---|
| solar_share | solar_share | $\hat{\alpha}_1 > 0$ | 2015–2025 |
| wind_share | wind_share | $\hat{\alpha}_1 > 0$ | 2015–2025 |
| new_renew_mw | new_renew_mw | $\hat{\alpha}_1 > 0$ | 2015–2025 |
| co2_per_mwh_t | co2_per_mwh_t | $\hat{\alpha}_1 < 0$ | 2015–2024 (51 NAs in 2025) |
| coal_share | gen_coal_mwh / gen_total_mwh | Null expected (falsification) | 2015–2025 |

**SEs:** clustered by state + Driscoll-Kraay.  
**Output path:** `results/<date>/h1_extras/`  
**Method tags:** `h1x_twfe_ai518210_lag1_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4 = baseline).  
**Status:** Added — **COMPLETE 2026-11-02**

**Results (2026-11-02, ctrl4, CL — baseline):**

| Outcome | b | SE | p | Verdict |
|---|---|---|---|---|
| new_renew_mw | **+70.8 MW** | 32.3 | **0.033** | **Supports H1 — only unambiguous significant result** |
| solar_share | −0.0001 | 0.0030 | 0.984 | Null |
| wind_share | −0.0084 | 0.0067 | 0.213 | Null |
| fossil_to_renew | +0.997 | 0.619 | 0.114 | Wrong sign; does not support H1 |
| coal_share | +0.0020 | 0.0075 | 0.793 | Null — falsification passes |
| co2_per_mwh_t | +0.0025 | 0.0061 | 0.689 | Null |

---

## §3 Nonlinearity

**Question:** Is the AI–renewable share relationship non-monotonic (inverted-U or U-shape)?

**Equation:**
$$Y_{it} = \alpha_1 \, \text{AI}_{i,t-1} + \alpha_2 \, \text{AI}_{i,t-1}^2 + \beta X_{it} + \mu_i + \lambda_t + \varepsilon_{it}$$

| Term | Column |
|---|---|
| $\text{AI}^2_{i,t-1}$ | ai_dc_per1000_lag1² (computed in load_panel.R as ai_sq_lag1) |

**Outcomes:** ln_ec, ln_ee, renew_share.  
**Turning point:** $-\hat{\alpha}_1 / (2\hat{\alpha}_2)$ with delta-method SE. Report whether it falls inside the observed within-state range of ai_dc_per1000_lag1.  
**Lind-Mehlum test:** for an interior extremum.  
**Sample, FE, SEs:** same as §1.  
**Output path:** `results/<date>/nonlin/`  
**Method tags:** `nonlin_twfe_ai518210sq_lag1_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4 = baseline).  
**Status:** Added (replaces Hansen as main nonlinearity test) — **COMPLETE 2026-11-02**

**Results (2026-11-02, ctrl4, proper LM test):** Proper delta-method LM test (slope b₁+2b₂·AI must be one-sided significant at both min and max of AI, SE includes cov(b₁,b₂), threshold |t|>1.645) run for all 8 outcomes: **all 8 FAIL**. b₂ p-values range 0.234–0.864. Example: ln_ec b₂=−0.003 (p=0.364), t at min=+0.84, t at max=−0.91 — neither clears 1.645. **No statistically significant evidence of nonlinearity for any outcome.** Results in `lm_proper.csv` (ctrl4 rows).

---

## §4 Heterogeneity

**Question:** Does the AI association differ by net electricity export status, electricity price level, or Census region (South)?

**Equation:**
$$Y_{it} = \alpha_1 \, \text{AI}_{i,t-1} + \gamma_1 (\text{AI}_{i,t-1} \times D_i) + \alpha_2 D_i + \beta X_{it} + \mu_i + \lambda_t + \varepsilon_{it}$$

| Moderator | Column | Definition |
|---|---|---|
| net_exporter | net_exporter (derived: gen_total_mwh > sales_mwh) | in-state generation exceeds retail sales that year |
| high_price | high_price (derived: price_c_kwh > national median by year) | above-median retail price that year |
| south | south (derived: Census South lookup) | AL, AR, DC, DE, FL, GA, KY, LA, MD, MS, NC, OK, SC, TN, TX, VA, WV |

**Note:** Mean-center AI and $D_i$ before interacting (done in load_panel.R).  
**Outcomes:** renew_share, ln_ec, ln_ee.  
**Output path:** `results/<date>/het/`  
**Method tags:** `het_twfe_ai518210_lag1_<mod>_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4 = baseline).  
**Status:** Added (from Fang et al. 2025, done better) — **COMPLETE 2026-11-02**

**Results (2026-11-02, ctrl4, renew_share):** AI × high_price_2015: γ₁ = +0.032, p = **0.003** — significant. High-price states show more positive AI–renewable association. AI × net_exporter_2015: γ₁ = −0.019, p = 0.091 — borderline. AI × south: γ₁ ≈ 0, p = 0.992 — null. Exploratory: 9 tests total (3 moderators × 3 outcomes); AI×high_price survives Bonferroni (0.05/9 = 0.0056). Sign was not pre-specified.

---

## §5 Dynamics

**Question:** Do AI data centers have different short-run vs. long-run associations with renewable energy outcomes?

**Equation (distributed lags):**
$$Y_{it} = \sum_{k=1}^{K} \alpha_k \, \text{AI}_{i,t-k} + \beta X_{it} + \mu_i + \lambda_t + \varepsilon_{it}$$

| Lag | Column | Needs |
|---|---|---|
| t−1 | ai_dc_per1000_lag1 | Already in panel |
| t−2 | ai_dc_per1000_lag2 | 2013 QCEW |
| t−3 | ai_dc_per1000_lag3 | 2012 QCEW |

**Sum:** $\sum_{k=1}^{3} \hat{\alpha}_k$ = medium-run cumulative association.  
**Long difference:** $\Delta Y_{i,2025-2015}$ on $\Delta \text{AI}_{i,2025-2015}$ with controls.  
**Sample:** 50 states; t−2 sample = 2017–2025; t−3 sample = 2018–2025.  
**Note:** Skip t−3 if 2012 QCEW not available.  
**Output path:** `results/<date>/dyn/`  
**Method tags:** `dyn_twfe_ai518210_lag<k>_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4 = baseline). Long-diff controls: dAI + dlngdp + dprice + dmanuf + dpop (no dtech — tech_share is mediator, omitted per ctrl4 spec).  
**Status:** Added — **PARTIAL COMPLETE 2026-11-02** (t-1 only + long difference; full-sample t-3 dropped per §0 item 14; 2017-2025 distributed lags run in 4e as P1)

**Bug in the results below (found 2026-11-03):** the code uses the 2025 AI value, so ΔAI is really 2014→2025, not 2014→2024 as labeled. That is why N = 46. The SEs labeled HC0 are classical. Corrected rerun: 4e check P2 (§0 item 19).

**Results (2026-11-02, ctrl4; version with the bug):** Long-difference results all insignificant (N = 46; AK, ND, SD, WY dropped). renew_share: b=−0.017, p=0.163. ln_ec: b=−0.009, p=0.342. ln_ee: b=+0.008, p=0.406. ΔAI (2014→2024) has no detectable association with ΔY (2015→2025). Consistent with small within-state AI variation (SD ≈ 0.57).

---

## §6 H2a — Mediation: Tech Workers

**Question:** Does AI data-center activity predict renewable outcomes through the technology-worker share (main) or HMA (memo)?

**Equations (Baron-Kenny three-step):**
$$Y_{it} = c_1 \, \text{AI}_{i,t-1} + \beta X + \mu_i + \lambda_t \tag{total effect}$$
$$M_{it} = a_1 \, \text{AI}_{i,t-1} + \beta X + \mu_i + \lambda_t \tag{first stage}$$
$$Y_{it} = c'_1 \, \text{AI}_{i,t-1} + b_1 M_{it} + \beta X + \mu_i + \lambda_t \tag{direct effect}$$

**Mediators:**

| Version | M column | Note |
|---|---|---|
| Main | tech_share | NAICS 5415 / total covered employment |
| Memo | hma | Built as AI × tech_share; first stage is mechanically positive — uninformative as falsification |

**Indirect effect:** $\hat{b}_1 \hat{e}_1$ with Sobel test + cluster bootstrap (999 reps, seed=42) for 95% CI.  
**Outcomes:** ln_ec, ln_ee, renew_share.  
**Support rule:** $\hat{b}_1 \hat{e}_1 > 0$ for renew_share (AI → more tech workers → more renewables).  
**Output path:** `results/2026-11-03/h2/`  
**Method tags:** `h2a_med_ai518210_lag1_M-techshare_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4; corrected from ctrl5 per §0 item 13)  
**Status:** Memo + change — **COMPLETE 2026-11-03**

**Results (2026-11-03, ctrl4, CL):**

| Mediator | Outcome | b1 (AI→M) | p(b1) | e1 (M→Y) | p(e1) | Indirect | Sobel p | Boot 95% CI | Channel? |
|---|---|---|---|---|---|---|---|---|---|
| tech_share_c | ln_ec | −0.000157 | 0.454 | −3.872 | 0.285 | +0.000608 | 0.536 | [−0.0020, +0.0032] | **No** |
| tech_share_c | ln_ee | −0.000157 | 0.454 | +6.006 | 0.145 | −0.000943 | 0.501 | [−0.0044, +0.0025] | **No** |
| tech_share_c | renew_share | −0.000157 | 0.454 | −1.179 | 0.816 | +0.000185 | 0.823 | [−0.0019, +0.0044] | **No** |
| hma | ln_ec | +0.042 | <0.001* | −0.001 | 0.991 | −0.000059 | 0.991 | [−0.0104, +0.0124] | **No** |
| hma | ln_ee | +0.042 | <0.001* | +0.124 | 0.524 | +0.005184 | 0.522 | [−0.0104, +0.0219] | **No** |
| hma | renew_share | +0.042 | <0.001* | −0.135 | 0.412 | −0.005613 | 0.409 | [−0.0217, +0.0066] | **No** |

*hma b1>0 is mechanical (HMA = AI × tech_share). First stage uninformative.  
tech_share mean-centered (grand mean = 0.01272 subtracted).  
**No H2a channel holds.** tech_share first stage fails (p=0.454). HMA downstream fails despite mechanical b1.

---

## §7 H2b — Mediation: Economic Density

**Question:** Does AI predict renewable outcomes through higher economic density (nonfarm GDP per square mile)?

Same three-step structure as §6 with M = ln_ea.

**Caveat (§0 item 9):** ln_ea is nearly redundant under state FE because land_sqmi is constant within states; within-state variation in EA is entirely driven by nonfarm GDP growth, which ln_gdp_pc and pop_growth already capture. **Confirmed 2026-11-03: within-state cor(ln_ea, ln_gdp_pc) = 0.943.**  
**Output path:** `results/2026-11-03/h2/`  
**Method tags:** `h2b_med_ai518210_lag1_M-lnea_ctrl4_w9901_cl-state_<outcome>_50s2015_2025` (ctrl4; corrected from ctrl5 per §0 item 13)  
**Status:** Memo (with redundancy caveat) — **COMPLETE 2026-11-03**

**Results (2026-11-03, ctrl4, CL):** b1 = −0.003362, p = 0.296 for all outcomes (single first-stage equation). Channel fails at first stage for all three outcomes. ln_gdp_pc absorbs AI→EA pathway (r=0.943 within state). Downstream (eq-b, eq-c) significant for ln_ec and ln_ee but irrelevant given broken first stage.

| Outcome | b1 (AI→ln_ea) | p(b1) | e1 (ln_ea→Y) | p(e1) | Indirect | Sobel p | Boot 95% CI | Channel? |
|---|---|---|---|---|---|---|---|---|
| ln_ec | −0.003362 | 0.296 | −0.333 | 0.018 | +0.001120 | 0.332 | [−0.0008, +0.0051] | **No** |
| ln_ee | −0.003362 | 0.296 | +0.403 | 0.006 | −0.001355 | 0.322 | [−0.0058, +0.0010] | **No** |
| renew_share | −0.003362 | 0.296 | −0.254 | 0.240 | +0.000855 | 0.430 | [−0.0009, +0.0050] | **No** |

---

## §8 H3 — Spatial

**Question:** Does AI concentration in one state spill over to neighboring states' renewable energy outcomes?

**Step 1 — Moran's I by year:**  
Compute Moran's I for renew_share residuals (after removing state+year FE) using both W matrices. Run for each year 2015–2025.

**Step 2 — SLX (baseline):**
$$Y_{it} = \alpha_1 \, \text{AI}_{i,t-1} + \theta_1 (W \cdot \text{AI}_{t-1})_i + \beta X + \mu_i + \lambda_t + \varepsilon_{it}$$

SLX has no $\rho$ term; $\hat{\theta}_1$ is the spillover directly.

**Step 3 — SDM (main):**
$$Y_{it} = \rho (W \cdot Y_t)_i + \alpha_1 \, \text{AI}_{i,t-1} + \theta_1 (W \cdot \text{AI}_{t-1})_i + \beta X + \mu_i + \lambda_t + \varepsilon_{it}$$

Report direct, indirect (spillover), and total effects with simulated SEs via `spatialreg::impacts()`.

| W matrix | File |
|---|---|
| Border (binary contiguity) | data/out/W_border_binary.csv |
| Inverse-distance (row-std) | data/out/W_inverse_distance_rowstd.csv |

**H3 support rule:** Indirect effect < 0 for renew_share (siphoning); > 0 for ln_ec; < 0 for ln_ee.  
**Main W:** invdist-50 (all 50 states). Border-48 and invdist-48 are checks.  
**Output path:** `results/2026-11-03/h3/`  
**Method tags:** h3_moran/slx/sdm with W_version and LYtrans columns  
**Status:** Memo + change (impacts decomposition per §0 item 1) — **COMPLETE 2026-11-03**

**Results (invdist-50, all outcomes):**

**Moran's I — renew_share:** I=0.094–0.157, p≤0.002 all years 2015–2025. Significant positive spatial clustering, rising over time.

**SLX (renew_share, clustered SEs):**
- b1=−0.014 (p=0.014), θ1=−0.055 (p=0.117), total=−0.069 (p=0.068)
- ln_ec, ln_ee: all null

**SDM (renew_share):**
- LYtrans=TRUE (valid, ρ=0.776): direct=−0.017(p=0.001), indirect=−0.252(p=0.063), total=−0.269(p=0.054)
- LYtrans=FALSE (ρ=0.617): direct=−0.015(p<0.001), indirect=−0.165(p=0.038), total=−0.181(p=0.029)

**ρ out of range:** LYtrans=TRUE gave ρ>1 for ln_ec and ln_ee with invdist W. This is the one-step bias formula overshooting, not a convergence failure.

**splm cross-check:** b1 and θ1 match to 5 d.p.; ρ differs slightly (ML approximation). Cross-check passes.

**Revised main spec (2026-11-03, §0 items 15–16):** LYtrans=FALSE for all three outcomes, because LYtrans=TRUE with demn=TRUE gives ρ = 1.406 for renew_share. Plug-in impacts on invdist-50: renew_share ρ=0.617, direct=−0.0155 (p<0.001), indirect=−0.1613 (p=0.035), total=−0.1768 (p=0.026). Results: `results/2026-11-03/h3_mainspec/`. The results listed above are the original 4d runs, and their impacts are means of draws.

**H3 reading (team, 2026-11-04; replaces the verdict below):** On 2015-2023, the only years the timing test can run, the renew_share spillover isn't significant, and with border weights neighbors' future AI carries the association rather than their past AI. The full-sample estimate (-0.161, p = 0.035) can't be separated from this reverse timing. H3 is not supported.

**Earlier H3 verdict, 2026-11-03, before the spillover placebo (main spec: SDM, LYtrans=FALSE, inverse-distance W, 50 states):** borderline: the renew_share spillover is negative (indirect −0.161) with p = 0.035 in the main spec, and p between about 0.03 and 0.09 across the other SDM versions and border W; in the SLX, θ1 has p about 0.11–0.12 and the total has p about 0.06–0.07. No spillover for ln_ec or ln_ee in the main spec.

---

## §9 Robustness

Follows `prompts/04e_robustness_stretch.md`. Core outcomes = ln_ec, ln_ee, renew_share. Controls = ctrl4 throughout. Clustered-by-state SEs are the basis for every conclusion.

| Check | Model | Outcome(s) | Expected | Note |
|---|---|---|---|---|
| fossil_to_renew | §1 model, swap Y | fossil_to_renew | $\hat{\alpha}_1 < 0$ supports H1 | N = 550 |
| SEDS energy per person | §1 model, swap Y | seds_mmbtu_pc | Ambiguous | 2015–2024; N = 500 |
| Data-center MW | §1 model, swap AI | all core | — | Only if Phase 2 built a state-year series; otherwise a "not run" row with the reason |
| Drop 2020 | §1, year ≠ 2020 | all core | Stable | COVID outlier check; N = 500 |
| Drop AK, HI | §1, contig48==1 | all core | Stable | Energy-isolated states; N = 528 |
| Drop VA | §1, state ≠ 'VA' | all core | Stable | Outlier state; N = 539 |
| Border W | §8 SLX only, border-48 | all core | Stable | N = 528. The border-W SDM is not rerun; cite `results/2026-11-03/h3/h3_sdm_impacts.csv` |
| RPS control: LBNL current RPS/CES schedule | Add `target_pct` | all core, new_renew_mw | Shrinks $\hat{\alpha}_1$ | Main RPS version (§0 item 21); N = 550 |
| RPS check: RPS only | Add `rps_target_pct` | all core, new_renew_mw | — | Labeled check; N = 550 |
| RPS check: June 2023 edition | Add `target_pct_ed2023`, 2015-2025; and on 2015-2023 beside the main version on the same years | all core, new_renew_mw | — | Labeled check; N = 550 and N = 450 |
| RPS check: without NY | Main version, state ≠ 'NY' | all core, new_renew_mw | — | NY's series breaks in 2018; N = 539 |
| AI with all ownerships (added 2026-11-04) | §1 with AI numerator = private + published government 518210 jobs | all core, new_renew_mw | Stable | Labeled check (§0 item 24); N = 550 |
| Next-year-AI placebo | Replace AI(t−1) with AI(t+1) | all core | Null | Falsification; 2015–2024, N = 496 (AK, ND, SD, WY lose 2024) |
| Placebo diagnostics (added 2026-11-03) | Same placebo with the lead not winsorized; and AI(t+1) and AI(t−1) in one model | all core, new_renew_mw | — | Run because the placebo is significant for renew_share and new_renew_mw. Labeled diagnostics; N = 496 |
| Gavins Point held in NE (added 2026-11-04) | §1 with new_renew_mw adjusted for NE and SD in 2016 and 2018 | new_renew_mw | — | Labeled check (§0 item 29); N = 550 |
| Spillover placebo (added 2026-11-04) | §8 SLX and SDM with W·AI(t+1) | all core | θ and indirect effect about 0 | Labeled falsification (§0 item 28); `results/<date>/h3_placebo/` |
| Spec curve: new_renew_mw | §1 model, swap Y | new_renew_mw, raw and per 1,000 MW of 2015 capacity | — | Only positive raw-MW result; not robust to scaling in 4b |
| Driscoll-Kraay SEs | Re-run §1 | all core | Often smaller with T = 11 | Labeled sensitivity only; never the basis for a conclusion |
| A8: Conley SEs | Re-run §1; `fixest` Conley from state centroids, 500 and 1,000 km | all core, new_renew_mw | — | Labeled check (§0 item 17) |
| P1: Distributed lags | AI t−1, t−2, t−3 and their sum with delta-method SE; lags built from ai_dc_per1000_lag1 so 2014 is usable | all core, new_renew_mw | — | 2017–2025; N = 450. t−1 alone on the same sample shown beside it (§0 item 14) |
| P2: Corrected long difference | ΔY 2015→2025 on ΔAI 2014→2024 + Δcontrols; heteroskedasticity-robust SEs | all core | — | N = 50 (§0 item 19) |

### Readings (team, 2026-11-04)

- **renew_share:** next year's AI predicts this year's share, and with both in one model the lag is about zero. Describe the negative association as reflecting where and when data-center jobs grow (reverse timing or selection), not AI lowering the renewable share.
- **new_renew_mw:** positive in raw MW, not robust to scaling, and its lead is also positive. With both in one model, neither is significant. Same caution.
- **H3:** On 2015-2023, the only years the timing test can run, the renew_share spillover isn't significant, and with border weights neighbors' future AI carries the association rather than their past AI. The full-sample estimate (-0.161, p = 0.035) can't be separated from this reverse timing. H3 is not supported. (`results/2026-11-04/h3_placebo/`)
- **RPS control and all-ownership AI:** they change no result.

**Output path:** `results/<date>/robustness/`  
**Method tags:** `rob_<spec>_ai518210_<lag>_ctrl4_w9901_cl-state_<outcome>_<sample>`  
**Status:** Memo + added

---

## §9b Fang Test

Follows `prompts/04h_fang_test.md`. Tests Fang, Lee & Li (2025), *Renewable Energy* 246, 122969, on Fang's variables, alongside the Zhang test (4b-4e). Output: `results/<date>/fang/`, tags prefixed `fang_`. **Status: done 2026-11-04.** Results: `results/2026-11-04/fang/`. Handoff: `docs/2026-11-04/phase-4h-fang-test.md`.

**Model (Fang eq. 2, all variables in logs, state FE):**
$$\ln ET_{it} = \beta_0 + \beta_1 \ln AI_{it} + \beta_2 \ln EPU_{it} + \sum_k \beta_k \ln CV_{kit} + \alpha_i + \varepsilon_{it}$$

**Columns (`data/fang_panel.csv`):** ET `re_bbtu`; AI `ai_postings` (Fang) and `dc_jobs` (ours), with `ai_dc_per1000` as a check; EPU `epu_composite`; EP `ep_tetcd`; GDP `gdp_real_musd2017`; POP `population`; EDU `edu_bach_per1000`.

**Fang's Table 2 AI coefficients, columns 1-6:** 0.0428, 0.0452, 0.0396, 0.0548, 0.0561, 0.0531. N = 204.

### Readings (2026-11-04)
All are associations. Data-center jobs (BLS, one consistent series) are the more reliable extension measure.
- **Replication doesn't reproduce on current SEDS.** Column 6 is -0.0188 (p = 0.317) against Fang's +0.0531. EIA changed how SEDS counts wind, solar, hydro and geothermal in Oct 2023 (https://www.eia.gov/state/seds/seds-change/index.php). k = 2.3-2.9 is our approximation of the old accounting. On an approximate rebuild of the old basis (k = 2.6), column 2 is +0.0342 (p = 0.025; Fang +0.0452) and column 6 is +0.0216 (p = 0.287). So the accounting change explains the sign, but the rebuild is smaller than Fang's and column 6 isn't significant.
- **Bridge:** on current SEDS, adding year FE moves postings to -0.1095 (p = 0.004). With the lag, clustering and longer sample, neither measure is significant: postings -0.0479 (p = 0.109), data-center jobs -0.0567 (p = 0.208).
- **EPU moderation:** in Fang's spec AI x EPU is positive for all three EPU measures (state: 0.0193, p = 0.002; Fang 0.0160). Under two-way FE, none is significant.
- **Placebo:** no failure, but it's weak evidence, because AI(t-1) isn't significant either and lead and lag correlate at about 0.71-0.72.
- **Robustness:** only postings with ctrl4 is significant (-0.0616, p = 0.034). The RPS control changes no result.
- **Heterogeneity:** exploratory, with no multiplicity correction. Fang's subgroup pattern doesn't reproduce.

### Reading the two AI measures
**In the postings extension (2019-2024), almost every year comes from a different edition. So a state's year-to-year change mixes real change with method changes.** Year effects remove shifts that hit all states proportionally. The share-of-national row can't test this: once year effects are in, it equals the postings row by construction (-0.0475 vs -0.0479). Anything uneven stays in as noise, and the edition overlap and share-change tables are the evidence on that. Data-center jobs (BLS, one consistent series) remain the more reliable extension measure.

### Expected samples
| Step | Measure | N |
|---|---|---|
| Replication, 2018-2021, with DC | ln(postings) | 204 |
| Same-vintage sample, 2019-2021, no lag (added) | ln(postings) | 153 |
| Lag AI, 2019-2021 | ln(postings) | 153 |
| Extension with lag, 2019-2024, with DC / no DC | ln(postings) | 306 / 300 |
| Extension with lag, 2015-2024, with DC / no DC | ln(data-center jobs) | 510 / 500 |

### Divergence list (Fang test)
| # | What Fang does | What we run | Why | Status |
|---|---|---|---|---|
| F1 | Real GDP in chained 2012 dollars | Chained 2017 (BEA's current series) | The 2012-dollar series is no longer current. Logs absorb the base-year level but not chain revisions | **Adopted** |
| F2 | AI Index postings 2018-2021; source year by year not stated | 2018 from the 2019 edition; 2019-2021 from the 2022 edition. Same-vintage 2019-2021 row beside it (N = 153) | Only route to N = 204. The 2019 edition's 2019 stops in September, and Burning Glass expanded coverage in 2020 | **Adopted (team, 2026-11-04)** |
| F3 | SE type not stated | Conventional SEs first, as the likely match; clustered by state in the bridge | The paper says only "standard errors" | **Adopted** |
| F4 | Extreme-weather split | Not run | Fang's split counts extreme hot and cold weather occurrences per year (PDF p. 5). Degree-day totals aren't that count, so the Nov 4 degree-day download doesn't change this | **Not run** |
| F5 | Data as of the paper | Current vintages of SEDS, BEA, NCSES and EPU | Exact matches aren't possible; compare sign, size and significance | **Noted** |
| F6 | Splits at "the mean across the 51 states," period not stated | Each state's 2018-2021 average against the mean of those averages | Keeps each state in one group | **Adopted** |
| F7 | Wind N = 164 | Nonzero wind state-years are 165 | One state-year differs in current SEDS | **Noted** |
| F8 | State FE only | Bridge: add year FE, lag AI, cluster, extend, drop DC, one at a time. Our test uses two-way FE, lag and clustering | Shows which step changes the answer | **Adopted (prompt)** |
| F9 | ln(AI postings) only | Also ln(data-center jobs), with per-1,000 as a check | Our count, from one consistent series | **Adopted (prompt)** |
| F10 | No lag step on the same sample | Added bridge row: 2019-2021 without a lag, before the lag row | There's no 2017 postings data, so the lag also drops 2018; this separates the two | **Adopted (team, 2026-11-04)** |
| F11 | Levels of postings only | Added row after the sample extension: ln(state share of national postings) | Planned as a test of whether year effects absorb edition shifts. **Corrected 2026-11-04:** with year FE it equals the postings row by construction, so it confirms the algebra and isn't a test | **Adopted (team, 2026-11-04); not a test** |
| F12 | Separate subgroup regressions | Fang's splits for comparability; interactions in one model as our test | Same as §0 item 5 | **Adopted (prompt)** |
| F13 | No placebo | AI(t+1), and both in one model | Same concern as the Zhang test | **Adopted (prompt)** |
| F14 | Splits "at the mean" | Mean split as written, plus a labeled median split | Fang's group sizes (104/100, 108/96, 100/104, 96/108 state-years) look like median splits. A mean split gives 80, 56, 48 and 76 in the high group | **Adopted 2026-11-04** |
| F15 | Net producer: production above consumption, 76 state-years | Annual average generation above retail sales: 120 state-years | Fang's rule is electricity production above consumption from EIA (PDF p. 4); the series isn't stated. EIA generation includes plants' sales outside the state. Other definitions: F19 | **Noted** |
| F17 | Fang's source year by year isn't stated | Labeled replication variant: each year as first published (2018 and Jan-Sep 2019 from the 2019 edition; 2020 from the 2021 edition; 2021 from the 2022 edition) | Added because the main replication doesn't reproduce Fang's sign; tests whether vintage choice explains it | **Adopted 2026-11-04 (diagnostic)** |
| F18 | SEDS renewables as published through about 2021: fossil fuel equivalency for wind, solar, hydro and geothermal | Current SEDS: captured-energy approach at 3,412 Btu/kWh, adopted Oct 2023. Labeled sensitivity rebuilds `re_bbtu` as biomass + k x (wind + solar + hydro + geothermal), k = 2.3, 2.6, 2.9. It's approximate: k is one number across years and states, and geothermal and solar direct use are treated like electricity | EIA's notice: https://www.eia.gov/state/seds/seds-change/index.php. The change shrinks those fuels against biomass. Fang names no SEDS release and was received Dec 2024, but says EIA's data ended in 2021 (PDF p. 3), and its Table 2 constants imply a mean log outcome of about 11.79, which fits the old basis, not the current one (11.44): `results/2026-11-04/fang/seds_basis_level_check.csv`. Tests whether the vintage of the outcome explains the failed replication | **Adopted 2026-11-04 (diagnostic)** |
| F19 | Net producer, Fang's rule on electricity from EIA (PDF p. 4); N = 76 and 128 (Table 3) | Same split in Fang's spec on two other definitions, on each state's 2018-2021 average: SEDS total energy production above consumption, and SEDS net interstate electricity flow below zero. `code/R/04h2_fang_net_producer.R` | Our main rule gives 120, not 76. Total energy gives 40, closer by count though not Fang's stated concept (electricity). Interstate flow gives 104, the closest electricity rule tried. None reaches 76 | **Adopted 2026-11-04 (team request, logged before running)** |
| F16 | Main postings series for the extension | Stays the stitched series, by edition. "Lightcast's own series" (`fig_4.4.12`) covers only CA, NY, TX and WA, so it can't be the main measure | `prompts/06_finish.md` section 2 | **Adopted 2026-11-04** |

### Finalize (prompt 08, section 1), pre-registered 2026-11-07 before running
Driver: `code/R/04h3_fang_finalize.R --date 2026-11-07`. Output: `results/2026-11-07/fang/`, tags `fang8_...`. Data: `data/seds_old_basis.csv` and `data/storm_events_state.csv` (`econ499r_starter/scripts/build_finalize_tables.py`; receipts `seds_old_basis.md`, `noaa_storm_events.md`). Both AI measures (ln postings, ln data-center jobs) everywhere. **Fang's spec:** state FE, conventional SEs, logs, 2018-2021, 51 including DC, controls ln EPU, EP, GDP, POP, EDU. **Our spec:** two-way FE, AI(t-1), clustered by state, 50 states without DC, postings 2019-2024 and jobs 2015-2024, same Fang controls (as in the 11-04 bridge).

| # | Analysis | Outcome | Expected sign if Fang's story holds | Notes |
|---|---|---|---|---|
| F20 | Splits table (Fang Tables 3-5): electricity consumption, electricity price, net producer, R&D, per capita income, four Census regions, plus extreme weather (F22) | ln RE (current SEDS) | Fang: positive in L_EleC, H_ElePri, Net_EleC, L_Tech, H_Income, H_ExtrW, West, Midwest | Per group: separate regressions above/below the 51-state mean, the same with a median split, and the interaction (difference, SE, p), in Fang's spec and ours. Rows that ran on 11-04 are copied from `results/2026-11-04/fang/fang_results.csv`; new rows: our-spec separate regressions and the extreme-weather group. Net producer and regions are binary or categorical, so mean/median don't apply |
| F21 | Negative indicator (Fang Supplement B) | ln fossil-fuel consumption (SEDS FFTCB); fossil share of total energy, FFTCB / TETCB, in levels | Negative | Both specs |
| F22 | Extreme-weather split (Fang Table 4, cols 5-6) | ln RE | Positive in H_ExtrW, null in L_ExtrW | Count = NOAA Storm Events records with event type Excessive Heat, Heat, Extreme Cold/Wind Chill or Cold/Wind Chill, per state-year. Group = each state's 2018-2021 average count against the 51-state mean (Fang's rule), plus median. Check: distinct episodes in place of records |
| F23 | Exact old SEDS basis, year by year | ln RE rebuilt | Fang's Table 2: +0.043 to +0.056 | **Rule (replaces the single k of F18 as the main old-basis series):** convert only the electricity parts of wind, solar, hydro and geothermal with k_t = HR_t / 3.412, where HR_t is EIA's fossil-fueled plant heat rate; leave geothermal direct use and residential solar thermal unconverted. Component-by-component comparison with the June 2023 SEDS release showed exactly this pattern, so 08's wording "convert wind, solar, hydro and geothermal" is applied to their electricity only. The all-components version is kept as a check. HR_t from EIA's bulk MER series (wind fossil-fuel equivalent / wind captured x 3.412), which equals the archived SEDS FFETK 2015-2021 to 0.001; MER Table A6 itself couldn't be pulled by script. Also reported: Table 2 on the archived June 2023 SEDS values as published (2018-2021 only) |
| F24 | Table 2 replication, columns 1-6 | ln RE rebuilt; ln RE archived | as above | Four versions side by side: Fang | current | k = 2.6 | rebuilt; archived as a fifth column |
| F25 | Our final spec on the rebuilt basis | ln RE rebuilt | none expected | Two-way FE, lag, clustered, no DC |
| F26 | Event study (optional, 08 1.5) | ln RE, current SEDS; rebuilt as a check | Fang: post-2022 positive; pre-2022 flat | Exposure = state's 2019 share of U.S. postings from the 2022 edition only. Y = sum_k beta_k (Exposure x 1[year = k]) + state FE + year FE + ctrl4; base year 2021; 2015-2024; 50 states without DC; clustered by state. Joint Wald tests: pre (2015-2020) and post (2022-2024) |

| F27 | **Deviation, added 2026-11-07 after seeing F24:** the F20/F22 splits (Fang's spec only: separate regressions and the interaction difference) rerun on the archived June 2023 SEDS outcome, 2018-2021 | ln RE archived | As F20 | Added because Table 2 reproduces on the archived basis (Fang's numbers inside our 95% CIs in all six columns) but not on current SEDS, so the subgroup comparison is only fair on the archived basis. Labeled as added after results; the pre-registered current-basis rows stay the main F20 rows |

All F20-F27 rows are exploratory and reported in full; no multiplicity correction (as F12).

### Edition overlap (`data/receipts/ai_index.md`)
| Year | Edition A | Edition B | Pearson r, shares | Rank correlation | SD of ln(share ratio) | Median state gap |
|---|---|---|---:|---:|---:|---:|
| 2019 | 2019 edition, Jan-Sep | 2022 edition, full year | 0.9978 | 0.9954 | 0.162 | 14.8% |
| 2020 | 2021 edition | 2022 edition | 1.0000 | 0.9996 | 0.012 | 0.7% |
| 2021 | 2022 edition, PDF map | 2022 edition, sheet | 1.0000 | 1.0000 | 0.000 | 0.0% |

**Reading it:** the state pattern is very similar across editions, but high correlations are driven by the ordering of large and small states, so they don't clear within-state noise. For 2019 the median state's share still differs by 14.8% (SD of the log ratio 0.162), part of which is Jan-Sep against the full year. For 2020, with both full years, the median gap is 0.7%, so a one-year revision within Burning Glass is small.

---

## §10 Stretch (drop if behind on Nov 17 deadline)

| Goal | Equation | Key parameter | Effort | Status |
|---|---|---|---|---|
| Moderation: broadband × AI | AI × broadband + broadband main effect, centered; AI slope at p25, p75 | interaction coefficient | Medium | 2016-2024, no 2020 (§0 item 22); N = 400 |
| Moderation: R&D share × AI | AI × rd_share + rd_share main effect, centered; AI slope at p25, p75. rd_share = R&D / panel nominal GDP | interaction coefficient | Medium | 2017-2023; N = 350 |
| Moderation: EPU-S × AI | Run in the Fang test (§9b), composite, national and state | interaction coefficient | — | Not repeated in the Zhang spec (`prompts/06_finish.md` section 3 lists broadband and R&D only) |
| Shift-share IV | $Z_{it}$ = state 2015 share of national 518210 jobs × national jobs in $t-1$ excluding state $i$, indexed to 2015 ($\times$ 1,000). `feols(Y ~ ctrl4 | state + year | ai_lag1 ~ Z)`, clustered. First stage, reduced form, KP F, KP rank test. F < 10 means uninformative | IV 2nd-stage $\hat{\alpha}_1$ | Medium | Lag aligned to AI(t−1); the 2015 base falls inside the sample, so a 2014-base version is a check. N = 550 |
| Hansen threshold | energy_equity as threshold variable | threshold value | — | **Dropped 2026-11-04** (§0 item 30) |

**Readings (2026-11-04):** IV uninformative: KP F = 2.81 (below 10), KP rank LM p = 0.081. No AI x broadband or AI x R&D interaction is significant. Hansen threshold not run.

**Output path:** `results/<date>/stretch/`  
**Status:** Memo + added

---

## §11 Georgia Solar Module

**Question:** At what cost will utility-scale solar reach grid parity in Georgia by 2035?

**Learning-curve model (Bolinger et al. 2022):**
$$C_t = C_{\text{base}} \left(\frac{X_t}{X_{\text{base}}}\right)^b, \quad b = \frac{\ln(1-\text{LR})}{\ln 2}$$

| Parameter | Value |
|---|---|
| LR (central) | 24% → b ≈ −0.396 |
| LR fan | 12%, 19%, 24%, 45% |
| $X_t$ | Global cumulative PV capacity (IRENA/OWID) |
| $C_{\text{base}}$ | Georgia utility-scale solar LCOE in base year |

**Capacity paths (2026-11-04):** IEA *World Energy Outlook 2025*, Annex A: Current Policies 8,067 GW, Stated Policies 8,855 GW, Net Zero 12,499 GW in 2035, from 2,164 GW in 2024. IEA's growth ratios are applied to IRENA's series; years between are log-linear.  
**Base:** Georgia COD 2023-2025, capacity-weighted LCOE without tax credits, $63.81/MWh, 17 projects.  
**Readings (2026-11-04):** at 24% on the central path, $37.06/MWh in 2035; range $14.51-$50.40 across 12 trajectories. Not forecasts of ours. LCOE rose from $49.0 in 2022 to $61.0 in 2025, so the curve's assumption isn't visible in recent data.  
**Output:** fan chart: 4 learning rates × 3 capacity paths (low/central/high) = 12 trajectories.  
**Note:** Learning curves are correlations, not causal. Georgia has no state-specific learning rate.  
**Output path:** `results/<date>/georgia/`  
**Method tags:** `ga_solar_lc_lr<LR>_cap-<path>_2025_2035`  
**Status:** Added (Phase 4f)

---

## §12 Tag Grammar

Full tag: `<block>_<model>_<ai-var>_<lag>_<controls>_<winsor>_<se>_<outcome>_<sample>`

| Field | Allowed values | Example |
|---|---|---|
| block | h1, h1x, nonlin, het, dyn, h2a, h2b, h3, rob, stretch, ga, fang | h1 |
| model | twfe, slx, sdm, med, lc | twfe |
| ai-var | ai518210 (private), ai518210sq, ai518210allown (private + published government; check only) | ai518210 |
| lag | lag1, lag2, lag3, lag1to3sum, longdiff, lead1, lead1lag1 | lag1 |
| controls | ctrl4 (ln_gdp_pc + manuf_share + price_c_kwh + pop_growth; baseline), ctrl5 (ctrl4 + tech_share; one sensitivity row only) | ctrl4 |
| winsor | w9901 (1/99 pooled), nowins | w9901 |
| se | cl-state (clustered by state), dk (Driscoll-Kraay), conley500, conley1000, hc1, ml (asymptotic ML) | cl-state |
| outcome | ln_ec, ln_ee, renew_share, solar_share, wind_share, fossil_to_renew, co2_per_mwh_t, coal_share, new_renew_mw, seds_mmbtu_pc | renew_share |
| sample | 50s2015_2025, 48s2015_2025, 50s2015_2024, 50s2015_2025no2020, 49s2015_2025noVA, 49s2015_2025noNY, 50s2017_2025, 50s2015_2023 | 50s2015_2025 |

**Rule:** Never reuse a tag whose meaning has changed. Change the spec → create a new tag.

---

## §13 Analysis Calendar

| Phase | Target date | Hours | Notes |
|---|---|---|---|
| 4a — spec + env | 2026-11-02 | 3 h | Today |
| 4b — TWFE | 2026-11-08 | 3 h | H1 core, extras, nonlin, het, dyn |
| 4c — mediation | 2026-11-11 | 3 h | H2a + H2b |
| 4d — spatial | 2026-11-14 | 4 h | Moran, SLX, SDM, impacts |
| 4e — robustness (+stretch) | 2026-11-17 | 4 h | **Steps 1–3 deadline**; stretch only if core done |
| 4f — Georgia solar | 2026-11-18 | 2 h | Stretch — drop if behind |
| 4g — results pack | 2026-11-21 | 3 h | Tables, figures, findings.md |
| Draft | 2026-11-24 | — | Hard deadline |
| Turn-in | 2026-12-01 | — | Hard deadline |

---

## §14 Extensions, Nov 2026

Follows `prompts/09_extend.md`; run log `docs/2026-11-07/extend-run-log.md`. Output: `results/2026-11-07/extend/`, tags `ext_...`. Each block is written here before its models run.

### Shared rules for this section
- **Main spec:** 50 states (no DC), two-way FE (state, year), AI(t-1), ctrl4, SEs clustered by state, outcomes and AI winsorized 1/99 (pooled), via `code/R/load_panel.R`.
- **Two AI measures in every main-spec model:** (a) private data-center jobs per 1,000 workers (`ai_dc_per1000`, NAICS 518210); (b) AI job postings per 1,000 workers (`ai_postings` / `total_jobs` x 1,000, from `data/fang_panel.csv`). Postings exist 2018-2025, so their lag covers 2019-2025. The edition caveats in section 9b apply. Using postings per 1,000 workers rather than in logs keeps both measures on the same scale as the Zhang test.
- **Families and BH q-values:** (i) by type (section 2), (ii) AI-impact outcomes (section 3), (iii) AI index (section 5). Within a family, BH q-values run over all its main-spec AI(t-1) rows, both measures pooled.
- **A finding requires** q < 0.10, plus a lead placebo that is "clearly smaller": AI(t+1) in place of AI(t-1) on the same sample, with |lead| < 0.5 x |lag| and lead p >= 0.10. Lead placebos run for every row with p < 0.10 (section 2) or q < 0.10 (section 3).
- **Winsorizing new outcomes:** each new outcome is winsorized 1/99, pooled over its available state-years, the same way `load_panel.R` treats the existing outcomes.

### §14.1 Cross-check against Fang (no year FE), pre-registered 2026-11-07
| # | Item | Spec | Expected | Notes |
|---|---|---|---|---|
| E1 | Descriptive statistics | — | — | Fang's Table A1 is in Supplementary Material A, which isn't in `literature/` as of 2026-11-07. Fallback, as the prompt allows: **means implied by Table 2's constants.** With Stata-style FE constants (constant = mean(Y) - sum of b x mean(X)), columns 1-6 give six equations in seven unknown means. We fix one, the mean of ln AI postings, at our value (same AI Index source), then solve the rest column by column. Compared with our means on the three bases (only ET differs). The gap is in our SD units; flag > 0.25 SD. Unit-shift candidates: ln 1,000 = 6.908; chained 2012 vs 2017 dollars (ln of the GDP price index ratio, about 0.07) |
| E2 | Table 2, columns 1-6, with controls | Fang | — | Reuses the F24 rows (`results/2026-11-07/fang/`): Fang published, current, k = 2.6, rebuilt, plus archived. Fang inside our 95% CI marked |
| E3 | Linear trend | Fang col. 6 + (year - 2018), current and rebuilt, both AI measures | If Fang's positive comes from shared trends, the trend absorbs it | |
| E4 | Trend placebo | ln(industry employment) in place of ln AI. Fang col. 6 (state FE, conventional SEs, 2018-2021, with DC) and our main spec (lag, two-way FE, ctrl4, clustered, 50 states, 2015-2024, ln employment winsorized), outcome ln RE current and rebuilt | Fang's spec: positive for any variable that trends up with renewables; ours: null | **Candidates (chosen before any data):** 621610 home health care; 624120 services for the elderly and disabled; 621511 medical laboratories; 812910 pet care (except veterinary); 541940 veterinary services; 621493 freestanding ambulatory surgical centers; 561612 security guards; 621420 outpatient mental health centers; 812199 other personal care; 621340 offices of physical, occupational and speech therapists; 541613 marketing consulting; 312140 distilleries. **Excluded on purpose:** transportation and warehousing (fuel use, and biofuels sit inside SEDS renewables), utilities, mining, tech and information industries (AI-related), and retail (NAICS 2022 recoded it, breaking 2022-2024). **Selection rule:** national private employment (QCEW US000, own_code 5, annual average), log growth 2018-2021. Keep the two closest to AI postings' 0.760 (sum of 51, 2018 to 2021). Only national growth is looked at before the choice |

**E4 choice (2026-11-07, from national growth only; no regression run yet; `logs/2026-11-07/placebo_industry_selection.csv`):** 312140 distilleries (log growth 2018-2021 = 0.315) and 812910 pet care, except veterinary (0.139). No candidate came close to postings' 0.760, so these are the two closest by the rule, not matches. The other ten grew between -0.033 and 0.122.

### §14.2 By renewable type, pre-registered 2026-11-07 (family "bytype")
Main spec, both AI measures, BH q-values over all 38 rows (19 outcomes x 2 measures); lead placebo for every row with p < 0.10. Data: `data/extend_outcomes.csv` (`econ499r_starter/scripts/build_extend_tables.py`, same EIA files and filters as `build_panel.py`: Total Electric Power Industry, nameplate capacity). In-state, 2015-2025 (SEDS 2015-2024).

| Outcomes | Measures | Expected sign | Why |
|---|---|---|---|
| Wind, utility-scale solar | Share of in-state generation (levels, zeros kept); ln generation (zeros dropped, N reported); MW added per 1,000 MW of 2015 total capacity (net change in nameplate) | Share: negative. ln generation and additions: positive | Data-center load raises total generation, mostly from gas, so shares fall even when wind and solar grow. Corporate procurement by data-center operators would raise wind and solar generation and additions (Fang's story) |
| Hydro, geothermal, biomass (wood + other biomass) | Same three | Zero | Resource-fixed or declining; no channel from AI |
| Small-scale solar | — | — | **Not in the panel** (EIA's state generation file is utility-scale); skipped as the prompt allows |
| SEDS wood and waste (WWTCB); biofuels (BFTCB: fuel ethanol, biodiesel, renewable diesel, other, losses and co-products) | ln consumption, current basis | Wood/waste: zero. Biofuels: zero | Biofuels follow transport fuel demand |
| SEDS renewables without all biomass (RETCB - BMTCB); without biofuels only (RETCB - BFTCB) | ln consumption, current basis | Without biomass: positive; without biofuels: zero or positive | Tests whether the negative total (bridge, 11-04) is transport fuel rather than power |

Reference row, outside the family: ln RETCB (current) in the main spec.

**Georgia (section 2.4):** implied change = coefficient x Georgia's change in AI(t-1): jobs, 2015 to 2025 (AI 2014 to 2024); postings, 2019 to 2025 (AI 2018 to 2024), the window postings allow. 95% CI from the coefficient's CI. Placed next to Georgia's actual change in the outcome over the same window (SEDS ends 2024). "At most" uses the end of the 95% CI farthest from zero. Not a forecast.

### §14.3 What AI has been associated with, pre-registered 2026-11-07 (family "impact")
Main spec, both AI measures, BH q-values over all 30 rows (15 outcomes x 2 measures); lead placebo for every row with q < 0.10; for outcomes that pass, one model with AI x restructured.

| Outcome | Expected sign | Why |
|---|---|---|
| ln sales per person: commercial | Positive | Much data-center load is billed as commercial |
| ln sales per person: industrial | Zero or positive | Some data centers take industrial tariffs |
| ln sales per person: residential | Zero | No direct channel |
| Retail price, commercial, cents/kWh | Positive | Load growth raises capacity costs |
| Retail price, industrial | Positive | Same |
| Retail price, residential | Positive | Costs shifted across classes |
| Gas share of in-state generation | Positive | New load met mostly by gas |
| Coal share | Zero or positive | Delayed retirements (e.g. Georgia's 2025 IRP) |
| Nuclear share | Negative | Fixed output, larger denominator |
| MW added per 1,000 MW of 2015 capacity: gas | Positive | Capacity for new load |
| MW added: solar | Positive | Procurement |
| MW added: wind | Positive | Procurement |
| Battery storage additions | — | **Not in the panel** (EIA's state capacity file has no storage category); skipped as the prompt allows |
| Net imports, (retail sales - in-state generation) / retail sales | Positive | Load grows faster than in-state generation |
| ln power-sector CO2 (`co2_power_t`) | Positive | More fossil generation |
| Power-sector CO2 per MWh (`co2_per_mwh_t`) | Positive | Gas and coal on the margin |

Note: MW added for solar and wind also appear in the "bytype" family. They are counted in both families, as the prompt lists them in both.

**Restructured market (registered before computing any state's value):** from EIA-861 (`data/raw/eia/HS861_2010-.xlsx`, already downloaded), the share of each state's 2015 total retail sales (MWh) sold by Energy-Only Providers (retail power marketers). **Restructured if the share is >= 10%.** Flag every state within 5 points of the cutoff (5-15%). The list of states on each side goes in `data/extend_restructured.csv` and the notebook. Source: EIA Form 861 annual data, sheets "Total Electric Industry" and "Energy Only Providers".

**Deviation X1 (logged 2026-11-07, after building the classification and before any section 3 model ran):** the pre-registered rule (EIA-861 Energy-Only Providers' share of 2015 retail sales >= 10%) classifies **Texas as regulated (0%)**. EIA's summary sheets don't report Texas's competitive retailers separately: they are bundled-service sellers with ownership "Retail Power Marketer". EIA-861's 2025 detail file (`data/raw/eia_forms/f8612025.zip`, `Sales_Ult_Cust_2025.xlsx`, already downloaded) puts 63.6% of Texas retail sales with retail power marketers. **Main classification:** the pre-registered 2015 rule with Texas set to restructured. 15 restructured states in the 50-state sample: CA, CT, DE, IL, MA, MD, ME, MT, NH, NJ, NY, OH, PA, RI, TX (DC also qualifies but is out of the sample). Near the cutoff (5-15%): CA 11.0, MI 9.1, NV 6.4. **Labeled check:** the share of 2025 sales by Retail Power Marketers >= 10% (bundled and energy-only rows). It moves CA (4.8%) and MT (0.9%) to regulated and keeps TX restructured. If an outcome passes, the AI x restructured model is reported under both.

**Deviation X2 (logged 2026-11-07, before any section 3 model ran):** ctrl4 includes the average retail price (`price_c_kwh`). With a sector's retail price as the outcome, that control would absorb most of the variation, because the average is a sales-weighted mix of the sector prices. **For the three price outcomes only, the controls are ctrl4 without `price_c_kwh`** (ln GDP per capita, manufacturing share, population growth). Tag model `twfe-ctrl3`. Every other outcome keeps ctrl4.

### §14.4 Why renewables grew nationally, pre-registered 2026-11-07
**Outcomes:** renewable share (`renew_share`), ln wind generation, ln solar generation (zeros dropped), winsorized as in section 14.2. Both AI measures.

**E4.1 Year effects:** the main two-way model with year dummies (base 2015) in place of absorbed year FE, AI(t-1) (jobs), ctrl4, clustered by state, 2015-2025. Year coefficients with 95% CIs, charted.

**E4.2 National drivers, 2015-2025** (`data/extend_drivers.csv`; receipts `drivers_sources.md`):
- **Solar cost:** LBNL Utility-Scale Solar (in hand). Capacity-weighted (MW-AC) mean of `pv_lcoe_no_tax_credits_2025_mwh` for PV projects by commercial-operation year.
- **Wind cost:** LBNL Land-Based Wind Market Report data file. **Blocked:** emp.lbl.gov returns HTTP 403 to scripted requests (2026-11-07), so it needs a browser download. Lazard (in hand) is a check only.
- **Solar ITC by year:** 30% before 2020, 26% for 2020-2021, 30% from 2022 (6% base x 5 with the wage and apprenticeship rules). Coded from P.L. 117-169 (govinfo), with PDF pages, and to be checked against CRS IF10479.
- **Wind PTC, share of full credit by construction-start year:** 2022+ = 100% (P.L. 117-169 section 13101(e)(2), PDF p. 90). The 2017-2021 phase-down values need CRS R43453. **Blocked:** crsreports.congress.gov returns HTTP 403 to scripted requests, so R43453 and IF10479 need a browser download.
- **Gas price:** Henry Hub spot, annual average (EIA RNGWHHDa).
- **State mandates:** LBNL current RPS/CES schedule, `target_pct` (in hand).
- **National AI totals:** sum of 50-state private 518210 jobs and of postings (in hand).
- **Resource:** NREL state tables can't be reached (nrel.gov doesn't resolve from this machine's sandbox), so the prompt's fallback applies. Wind (solar) resource = the state's wind (solar) capacity factor in 2015, generation / (nameplate MW x 8,760). A state with under 10 MW in 2015 uses the first later year with at least 10 MW; a state that never reaches 10 MW gets 0, with a flag.
- **2015 gas share** of in-state generation.

**E4.3 Drivers model:** Y_st = mu_s + b1 RPS_st + b2 (solarCF_s x solarLCOE_t) + b3 (windCF_s x windLCOE_t) + b4 (solarCF_s x ITC_t) + b5 (windCF_s x PTC_t) + b6 (gasshare2015_s x HH_t) + national main effects of solarLCOE, windLCOE, ITC, PTC, HH + a AI_s,t-1 + ctrl4. State FE, no year FE, clustered by state.
- **Deviation X3 (interim, logged before running):** until the CRS PDFs and the LBNL wind file arrive, the model runs **without b3, b5 and the windLCOE and PTC main effects**, labeled `drivers-interim`. The full model runs in pass 2 if the files are provided.
- **Reported:** (a) the fitted national driver path, the mean over states of the driver terms by year, normalized to 2015 = 0, against the year effects: correlation and R-squared (corr^2); (b) the AI coefficient in three models: state FE only (ctrl4, no year FE), the drivers model, and two-way FE.
- **Expected:** with state FE only, AI is positive for all three outcomes (it trends up with renewables). With drivers, it moves toward zero. Two-way FE as in sections 14.2 and 4b.

**Deviation X4 (logged 2026-11-07, after building the resource measures and before any section 4 model ran):** the registered fallback (capacity factor in 2015, or the first year with at least 10 MW) gave implausible values where a state's first plants came online mid-year (wind 0.003 in NC; solar 0.001 to 0.06 in WY, MN, AR and others), because a full year's capacity is divided into a partial year's generation. **Revised rule:** CF = generation_y / (mean of nameplate in y-1 and y x 8,760), in the first year y >= 2015 whose previous year already had at least 10 MW (2014 nameplate from `existcapacity_annual.xlsx`, same filter as the panel). A state that never qualifies gets 0, with a flag.

### §14.5 Pass 2 additions (team, 2026-11-07), pre-registered before running
Driver: `code/R/09e_pass2_checks.R`. Tags `ext_p2_...`.

| # | Item | Spec | Notes |
|---|---|---|---|
| P1 | **June 2023 SEDS (archived release) is now the main old-basis series.** Rerun Fang col. 6 with a linear trend, and both placebo industries in Fang's spec, on it; rerun the bridge's final spec on it | Fang spec: as E3-E4, 2018-2021. Final spec: two-way FE, AI(t-1), Fang's controls, clustered, no DC | The archive ends in 2021, so the final spec on it is limited to 2015-2021 (jobs) and 2019-2021 (postings). The current and rebuilt series run on the same shortened samples beside it, so only the basis differs |
| P2 | **State-specific linear trends** | Main spec + state x (year - 2015) slopes (fixest `state[t]`), year FE kept | Run on: H1 core (ln_ec, ln_ee, renew_share), the whole by-type family (section 14.2), the final bridge spec (ln RE current, rebuilt and archived), and both placebo industries in our spec. Both AI measures. Reported next to the main estimates. Not BH-adjusted (a robustness check, not a new family) |
| P3 | Postings and ln wind generation (q = 0.086) | — | **Rule:** a finding only if it survives P2 and also holds with jobs. Jobs already fails (lead larger than lag), so it stays **exploratory** whatever P2 shows. It also runs against the expected sign |
| P4 | Biomass rows | — | Display only: wood/waste and renewables without all biomass, next to biofuels and the total |
| P8 | Section 3 bounds per within-state SD of AI | Same models | Estimate and CI x within-state SD of AI(t-1) (after state and year means), as in the Zhang results |
| P9 | **Relevance test, reported before the outcome results** | ln commercial sales per person on AI(t-1), main spec | For every AI measure and index (jobs, postings, and the section 5 indices and sub-indices). Plus a version with separate slopes for VA, TX and GA: AI(t-1) + AI(t-1) x 1[VA] + AI(t-1) x 1[TX] + AI(t-1) x 1[GA], reporting each state's slope (common + own) and the rest-of-sample slope. Expected: positive. If AI doesn't predict commercial sales, it isn't measuring electricity-relevant AI activity |
| P11 | Gap decomposition, Table 2 columns 1, 2 and 6 | Fang spec, AI coefficient, both measures | Gap = archived - current. Accounting share = (rebuilt - current) / gap; data-revision share = (archived - rebuilt) / gap |

### §14.6 Pass 2, part 2 (team, 2026-11-07), pre-registered before running
**B1. Full drivers model (section 14.4).** Wind cost = LBNL Land-Based Wind 2026 data file, sheet "Wind LCOE Over Time", generation-weighted LCOE (2025 $/MWh) by commercial-operation year. Wind PTC, share of the full credit by construction-start year: 100% through 2016, 80% (2017), 60% (2018), 40% (2019), 60% (2020) from CRS R43453, p. 2 [PDF p. 5]. 60% (2021) from P.L. 116-260, Div. EE, sec. 131(c)(1), 134 Stat. 3052 [PDF p. 1873], which extends 45(b)(5)(D) to construction beginning before Jan. 1, 2022. 100% (2022-2025) from P.L. 117-169, sec. 13101(e)(2) [PDF p. 90]. Solar ITC: 30% (2015-2019) and 26% (2020-2021) from CRS IF10479, p. 1, Table 1 [PDF p. 1]; 30% (2022-2025) from P.L. 117-169 [PDF pp. 98, 103]. R46865 (2024) doesn't state the 2021 wind rate, so it's not used for a value. Same model as E4.3, now with b3, b5 and the wind main effects; label `drivers`; section 4 becomes final. The interim rows stay in the results file, labeled.

**B2. Fang's Table A1 and Supplement B.** The file received was the article, not the supplement (same SHA-256), so these comparisons **can't run**. The implied-means comparison stays.

**B3. Section 5 index ("infrastructure + talent"), 2018-2023 main; 2015-2023 check without postings.**
- Infrastructure (QCEW NAICS 518210, private, state rows, from `data/raw/bls/qcew_YYYY_518210.csv`; non-disclosed cells missing): ln(jobs per 1,000 workers); ln(establishments per million residents); ln(total 518210 wages per worker in the state).
- Talent: ln(AI postings per 1,000 workers); ln(OEWS computer and information research scientists per 1,000 workers), SOC 15-1111 (2015-2018) = 15-1221 (2019+), same title. **Dropped as inconsistent over 2018-2023 (no splice):** software developers (2018: 15-1132 + 15-1133, without QA testers; 2019-2020: 15-1256, developers + QA testers; 2021+: 15-1252, with 15-1253 separate) and data scientists (no category in 2018; 2019-2020: 15-2098, combined with "all other" math science; 2021+: 15-2051). OEWS `**` and `#` are missing.
- Innovation: **dropped.** AIPD 2023 is downloaded but unused: inventor locations (PatentsView) weren't available. The AI investment series (below) covers one year, so it can't be a dimension.
- Index A: z-score each component (pooled over the index sample), average within dimension, then average the two dimensions. Index B: first principal component of the z-scored components, with loadings and variance explained. Sub-indices: infrastructure, talent. Only state-years with every component (no imputation); coverage table.
- Diagnostics: component correlations, Cronbach's alpha, within-state SD. Cross-state checks of the 2024 index: BTOS 2024 average share of firms using AI (`State.xlsx`; question asked from Sept 2023, wording updated, see `AI_Question_Wording_Updates.pdf`; multi-state firms are excluded from state estimates). Also Epoch current IT MW (29 states) and Quid 2025 investment, as rank correlations.
- Use: H1 core, the 19 by-type outcomes and the 15 section 3 outcomes on each of Index A, Index B, infrastructure and talent (AI(t-1), main spec). Effects per within-state SD. **Family "index":** BH over all these rows.
- **Relevance first (P9 rule):** ln commercial sales per person on each index, pooled and with VA, TX and GA slopes.
- Measurement-error check: 2SLS, postings per 1,000 instrumented by jobs per 1,000, and the reverse, same FE and controls, outcomes H1 core. First-stage F reported; F < 10 = uninformative.

**B4. Permutation-style rank (replaces reading the VA/TX/GA p-values as tests).** ln commercial sales per person on AI(t-1) x 1[state], one slope per state (50 slopes), ctrl4, two-way FE. Report the ranks of VA, TX and GA among the 50 slopes, for jobs, postings and Index A. The VA/TX/GA p-values aren't reported as tests (one cluster each).

**B6. Distillery placebo.** Report N and the states with any suppressed (zero or missing) year in 2014-2024. Rerun Fang's spec and our spec, with and without state trends, on states with no suppressed year.

**Add-on (team, 2026-11-07).**
- **A1. AI private investment by state** (Quid via AI Index 2026, Fig. 4.2.15 data, `data/raw/aiindex/ed2026_fig_4.2.15.csv`). It covers **2025 only**, so per the rule it's used only as a grouping and as a cross-state check, not as a regressor or index dimension. Blank = missing.
- **A2. Groupings (cut points fixed now, from the earliest year available):** (a) 2025 total investment: >= $1B / $100M-$1B / < $100M; states without data are excluded from this grouping. (b) Thirds (tertiles over the states with data) of 2025 investment per TWh of 2015 retail sales; and thirds of 2015 518210 jobs per TWh of 2015 retail sales. For each grouping: AI(t-1) x group (base = lowest group), main spec, both AI measures, on H1 core, the by-type outcomes and the queue outcomes (A4). Reported: slope by group; joint Wald test of group differences (2 df). BH q-values over the joint tests within each grouping.
- **A3. Land as a moderator:** NREL technical potential isn't reachable (nrel.gov doesn't resolve here), so **room = land area (sq mi) per TWh of 2015 retail sales**, centered. AI(t-1) x room, main spec, both measures, H1 core and by-type; BH over the interaction terms.
- **A4. Queue outcome** (LBNL Queued Up 2026, https://emp.lbl.gov/queues): MW entering queues, by state and year of entry, for solar, wind, storage and gas, per 1,000 MW of 2015 capacity. Main spec, lead placebo, and part of the section 3 family's BH. **Blocked:** HTTP 403 to scripted requests. It runs if the file is downloaded by hand; otherwise it's listed as not run.
- **A5.** Every section 5 and add-on result is run on all 50 states and again **without CA, CO and DE**. My reading of "every result" is every section 5 and add-on result; earlier sections aren't rerun.

**Deviation X5 (logged 2026-11-07, after seeing A3 results):** the registered land moderator (land per TWh of 2015 sales, in levels) is dominated by Alaska (92,710 sq mi per TWh against 10,245 for the next state, MT), and 11 of 44 interactions have q < 0.10. **Added, labeled as post hoc sensitivities:** (i) the same model with ln(land per TWh), centered; (ii) the level version without AK. Same outcomes, measures and BH grouping. The registered rows stay as the A3 result; the sensitivities decide only whether it's described as an Alaska effect.

**B2 update (2026-11-07, logged before running):** the supplement arrived (`literature/Fang_Lee_Li_2025_supplement.docx`), so B2 runs. Driver: `code/R/09h_fang_supplement.R`.
- **Table A1 comparison:** ours vs Fang's N, mean, SD, min and max for ln ET (current, June 2023, rebuilt, k = 2.6), ln AI postings, ln EPU, ln EP, ln GDP, ln POP (thousands) and ln EDU, 2018-2021 with DC. The gap is given in our SD units and in Fang's; flag > 0.25 SD. Unit-shift candidates now include ln 2 (a doubled index) for EPU, ln 1,000, and 2012 vs 2017 dollars.
- **Supplement B1, negative indicators, compared by number:** Fang's col. 6 spec (state FE, conventional SEs, 2018-2021, with DC) with ln SEDS coal (CLTCB), ln natural gas (NGTCB) and ln petroleum (PATCB) consumption as outcomes, current SEDS and the June 2023 release. Reported: our AI coefficient and t statistic next to Fang's (-0.178, t -1.43; 0.0023, t 0.13; -0.0160, t -1.08), whether Fang's value is inside our 95% CI, and N (Fang: coal 192, gas 204, petroleum 204; coal drops zero-coal state-years).

### §14.7 Fang Supplement B1 columns 1-2 and B2, pre-registered 2026-11-09 before running
Request: fill in the Fang items for the explained notebook (prompt of 2026-11-09, item C). Driver: `code/R/09i_fang_supplement_b.R`; output `results/2026-11-09/fang_supp/`. Fang's published values are typed in the driver from `literature/Fang_Lee_Li_2025_supplement.docx` (Tables B1 and B2), as in `09h`.
- **Spec:** Fang's Table 2 column 6 (state FE only, conventional SEs, 2018-2021, 50 states + DC, controls ln EPU, ln EP, ln GDP, ln POP, ln EDU), as in §14.6 B2.
- **Data versions:** both, side by side: SEDS as published in June 2023 (`complete_seds_2021.zip`, Fang's version; Table A1 matches on it) and current SEDS.
- **B1 col. 1 (AI share):** ln AI postings replaced by ln of AI's share of the state's postings (`ai_share_of_state_pct`); outcome ln renewable consumption.
- **B1 col. 2 (TRP):** outcome ln SEDS renewable production (REPRB: archive for June 2023; `Prod_dataset.xlsx` for current); AI as in column 6. Fang's columns 1 and 2 are identical in every cell (noted in `data/receipts/fang_supplement.md`); we report both of ours.
- **B2 col. 1 (winsorize):** every model variable winsorized at its pooled 99th percentile, upper tail only ("replacing values beyond 99% with 99%"); outcome ln renewable consumption.
- **B2 cols. 2-5:** on the winsorized sample, controls added cumulatively as in Fang's table: CV1 + ln energy intensity (SEDS total energy consumption TETCB / real GDP); CV2 + ln HDD; CV3 + ln CDD; CV4 + ln energy expenditure per person (SEDS TETCV / population). HDD and CDD from `data/noaa_degree_days.csv` cover the 48 contiguous states, so cols. 3-5 have N = 192 against Fang's 203. **CV4 runs on June 2023 SEDS only:** current SEDS expenditures (TETCV) aren't in our raw files (`pr_all.csv` has prices only), and price x consumption doesn't reproduce TETCV (ratio 0.43-0.90 by state in the archive), so the current-basis column 5 is not run.
- **Reported:** our AI coefficient, t, p, 95% CI and N next to Fang's coefficient, t and N; whether Fang's value is inside our CI. No multiple-testing claim; comparison only.
- **Not run (closed 2026-12-02 as "not run: file not provided", §16.1 (c)):** Fang col. 6 with GDP in chained 2012 dollars. BEA's archive of earlier releases (apps.bea.gov/histdatacore) lists its files only in a browser, so the 2012-dollar vintage can't be fetched by script; a person must download it.

## §15 Fang-focused retest, Nov 2026

Follows `prompts/11_fang_focus.md`; change log `docs/2026-11-25/fang-focus-run-log.md`. Output: `results/2026-11-25/fang_focus/{tables,figures}/`, tags `ff_...`. Each block is written here before its models run. No prompt 10 or earlier prompt 11 results exist in `results/` (checked 2026-11-25: folders are 2026-11-02 to 2026-11-09 only), so nothing from them is reused.

### §15.0 Step 0 and predictions (written 2026-11-25, after Step 0 and before any other model)
**Step 0 reproduced** (`code/R/11a_step0.R`, `results/2026-11-25/fang_focus/tables/step0_checks.csv`), all four within rounding: Fang col. 6 on June 2023 SEDS 0.0348 (p 0.057, N 204); current SEDS -0.0188 (p 0.317); + linear trend (June 2023) -0.0419 (p 0.121); pet-care placebo 0.298 (p 0.003, N 202).

**Predictions (before running anything else):**
- P1 (AI power index -> ln wind + solar generation) and P2 (-> ln ET) stay near zero, possibly slightly positive at lags of 2-3 years.
- P3 (-> ln gas generation) is null or small and positive. The gas *share* was already null in 09c.
- Batteries complement solar: new solar follows past battery build-out and vice versa (positive), not negative.
- AI postings correlate weakly with EPRI data-center power across states; commercial load correlates strongly.

### §15.1 Shared rules, pre-registered 2026-11-25 before any model below runs
- **Drivers:** `code/R/11a_step0.R` (Step 0), `code/R/11b_fang_focus.R` (Parts A, E, F, G1, G2, G4, H), `code/python/11_dml.py` (G3), `code/python/11_fang_focus_tables.py` (validation, tables, figures). Data: `econ499r_starter/scripts/build_fang_focus_tables.py` writes `data/ff_panel.csv` (51 areas x 2015-2025) and `data/ff_validation_2023.csv`.
- **Sample:** Fang's 50 states + DC, 2018 to the latest year each model's variables allow. SEDS (Y1, Y2, energy price) and EDU end in 2024, so any model with Y1, Y2, energy price or EDU ends in 2024. The 09d drivers have no DC row, and NOAA (D3) covers the 48 contiguous states, so any model with them drops DC (and AK, HI). N is reported for every row.
- **Form:** Fang's log form, no winsorizing (Fang does not winsorize; this differs from the 09 main spec on purpose, to stay comparable with Fang).
- **Fang controls (CF):** ln EPU (annual mean of the monthly composite state index, `epu_composite`), ln energy price (SEDS TETCD), ln real GDP (BEA SAGDP9, chained 2017 dollars, current vintage), ln population (thousands), ln EDU. **Every main spec is also run without ln EDU** (so 2025 can enter where nothing else stops it).
- **09d drivers (DRV), reused:** `rps_target` (LBNL current schedule), solarCF x solar LCOE, windCF x wind LCOE, solarCF x ITC, windCF x PTC, gas share 2015 x Henry Hub. National main effects are absorbed by year FE.
- **New controls (D):** D3 ln CDD, ln HDD, PDSI (annual mean of monthly; NOAA nClimDiv statewide, 48 states). D4 ln gas price to electric power ($/Mcf, EIA NG_PRI_SUM_A_EPG0_PEU; withheld cells stay missing: 25-40 of 51 areas reported per year, so D4 cuts the sample sharply). D6 data-center sales-tax break in force at t (`data/raw/dc_incentives/dc_incentives_coded.csv`; in force when year >= first_effective_year; states with an exemption on the JLARC 2024 map but no verified year are coded in force for all panel years and flagged `confidence = low`; states without an exemption are 0, except KS and MA coded from 2025). D7 restructured (09 X1 main classification) x (year - 2018). **D5 (governor party, trifecta) is not run:** NCSL's yearly tables need a login, Ballotpedia refuses scripted requests, and Wikipedia's tables encode party only in cell colours. Reported as unreachable.
- **"All controls" = CF + DRV + D3 + D4 + D6 + D7.** Because D3 and D4 drop rows, every "all controls" row is paired with the Fang-controls row on the same reduced sample.
- **AI timing:** AI at t-1, controls at t. Year FE and SEs clustered by state unless the row says otherwise.
- **Decision rule (unchanged from 09):** a finding needs BH q < 0.10 within its family, and a lead clearly smaller than the lag: AI(t+1) in place of AI(t-1) on the same sample, |lead| < 0.5 x |lag| and lead p >= 0.10. Part A's "lead added alongside the lag" version is also shown, but the decision uses the 09 replacement version. Everything is an association.

### §15.2 Part A: Fang extended in time (display; no BH family)
Outcome Y1 (ln ET, current SEDS), 2018-2024, AI measure A1 (ln postings); repeated with A2 (ln DC jobs) and A7.
| Step | Spec |
|---|---|
| A0 | Fang col. 6 as published: ln AI(t), CF, state FE, conventional SEs |
| A1 | + linear trend (year - 2018) |
| A2 | trend replaced by year FE |
| A3 | ln AI(t-1) in place of ln AI(t) |
| A4 | SEs clustered by state (the bridge's final step) |
| A5 | lead check: A4 + ln AI(t+1) |
| A0-A5 | each also without ln EDU |
**Distributed lags (feed family "delays", §15.5 F1):** A4 spec with AI at t, t-1, t-2, t-3; coefficients, cumulative sum with delta-method SE, joint Wald F of the four. For A1, A2, A7 on Y1, Y3, Y5. A1 lags need postings from 2018, so A1 DL models run on 2021-2024 (Y1) / 2021-2025 without EDU and energy price is not attempted (kept identical across outcomes: CF included, 2021-2024).
**AI postings definition:** the edition breaks are documented in `data/receipts/ai_index.md` (Burning Glass 2018; Emsi Burning Glass 2019-2021; Lightcast 2022 on, with method changes noted in the 2021, 2023, 2024 and 2026 editions). Each year 2022-2025 comes from a different edition. Flagged in the notebook; year FE absorb proportional shifts only.

### §15.3 Outcomes and AI measures
**Outcomes:** Y1 ln SEDS RETCB (current). Y2 ln(SEDS WYTCB + SOTCB + GETCB). Y3 ln(wind + solar generation, MWh; EIA state generation file, Total Electric Power Industry, as the panel). Y4 renewable share of in-state generation (`renew_share`). Y5 ln(natural gas generation, MWh). Y6a coal capacity retired (MW) by state and retirement year (EIA-860 2025, "Retired and Canceled", status RE, Energy Source 1 in BIT/SUB/LIG/ANT/RC/WC/SGC). Y6b delayed coal retirements: count (and MW) of coal generators in vintage v-1's Operable sheet with Planned Retirement Year <= v that are still in vintage v's Operable sheet with a later or blank planned year; assigned to year v (vintages 2017-2025, so v = 2018-2025). Y6 are levels (zeros are real zeros). **Y7 (Queued Up) is not run:** no hand-downloaded file is in `data/raw/lbnl_queued_up/`.
**AI measures:** A1 ln postings. A2 ln private 518210 jobs (suppressed = missing, as 09). A3 ln commercial sales (MWh). A4 ln commercial - ln residential sales. A5 EPRI 2023 data-center share of state electricity (%) x 1(year >= 2023), levels; `data/raw/epri/` Table A1, printed pp. 27-28; 44 states listed; AK, AR, DE, MS, VT, WV and DC are not in the table and stay missing for 2023+. A6 tool index = PC1 of z(A1) and z(postings per 1,000 workers). A7 power index = PC1 of z(DC jobs per 1,000 workers), z(commercial sales per capita), z(A4). z-scores and PCs pooled over all area-years with every component (51 areas, 2015-2025 for A7; 2018-2025 for A6); sign set so the first component loads positively; loadings and variance share reported. **A3 and A7 contain commercial sales; Y4 rows with them are labelled "mechanical risk".**
**Validation (cross-section, 2023 values, before outcome models):** Spearman correlation of A1-A7 with: EPRI 2023 data-center MWh; PNNL IM3 atlas (GitHub commit 74ab37d, OSTI 2550666) facility count (unique ids over point, building and campus layers) and footprint (sum of building-layer sqft; campus-layer sum as a check); Anthropic Economic Index state AUI (latest public snapshot, period 2026-04/05, **not 2025**: the public tool serves only the latest period); Census BTOS share of firms using AI, mean of all biweekly periods 2023 P19 to 2025 P20 (`AI_Core_Questions.xlsx`, before the late-2025 wording change). N per pair. Top 10 states by |rank(A1) - rank(EPRI MWh)|.

### §15.4 Part E: primary tests (family "primary", 3 tests)
Extended sample 2018-2024, year FE, AI(t-1), clustered by state, **all controls** (§15.1).
| # | AI | Outcome |
|---|---|---|
| P1 | A7 | Y3 ln wind + solar generation |
| P2 | A7 | Y1 ln ET |
| P3 | A7 | Y5 ln gas generation |
BH q over these three (version a). Reported alongside, not in the family: (b) Fang's controls only (full sample and the (a) sample); (c) all controls without energy price; P1-P3 with A1 in place of A7, versions (a)-(c). Each with the lead check (09 replacement version) and 95% CI.

### §15.5 Part F: why-no-effect families (exploratory; BH within each)
- **F1 delays (9 tests):** cumulative sum t..t-3 for A1, A2, A7 x Y1, Y3, Y5 (§15.2), Fang controls (the all-controls sample would leave too few years once three lags are taken). Joint F reported.
- **F2 tool vs power (6 tests):** A6(t-1) and A7(t-1) in one model, Y1, Y3, Y5, Fang controls + DRV. Question: opposite signs?
- **F3 saturation (8 tests):** AI(t-1) x 1(2018 renewable share > median of 51) and, separately, AI(t-1) x 1(mostly CAISO or ERCOT: CA, TX), for A1 and A7, outcomes Y1, Y3; the interaction term is the test. Fang controls + DRV.
- **F4 batteries (4 tests):** battery_per1000 = operable battery MW (prime mover BA; EIA-860 Operable sheet of vintage y; 2015-2016 rebuilt from the 2017 vintage by operating and retirement years) per 1,000 MW of the state's total nameplate capacity in y. new_solar_mw = MW of solar added per 1,000 MW of 2015 capacity (09 `add_solar_per1000`). Tests: (i) A7(t-1) -> battery_per1000; (ii) new_solar_mw(t) on battery_per1000(t-1), and battery_per1000(t) on new_solar_mw(t-1) (two tests); (iii) A7(t-1) x battery_per1000(t-1) on Y3. Fang controls + DRV. Expect (ii) positive.
- **F5 policy channel (4 tests):** rps_target(t+1) and rps_target(t+2) on A1(t) and A7(t), Fang controls (no DRV, since it contains rps_target). **Positive control (reported, its own 2-row family):** ln wind generation and Y3 on rps_target lags 0-5 jointly, state + year FE, clustered; the test is the sum of lags 0-5. The LBNL schedule in the panel starts 2015, so lags 0-5 leave 2020-2025; if the June 2026 LBNL file gives targets before 2015, they are used to extend back to 2015 (logged as a data choice, not a deviation). Benchmark: Deschenes, Malloy & McDonald (NBER w31568) find RPS raises wind, not solar, most of it about 5 years later.
- **F6 out-of-state buying (2 tests):** 9 census divisions x year; generation MWh, SEDS Btu and postings summed; DC jobs summed; commercial and residential sales summed (A7 rebuilt at division level from the summed components); Fang controls population-weighted means (logs of sums for GDP and population). P1 and P2 with Fang controls, division and year FE, SEs clustered by division (9 clusters: also wild-cluster-free conventional SEs shown). Exploratory, small N.
- **F7 tax-break first stage (no IV):** states whose D6 first_effective_year is 2016-2025 (in-sample adopters); event study of A2 and A3 (ln) on event-time dummies -3..+3 (endpoints binned; -1 omitted), state + year FE, never-adopters and always-in-force states as controls, clustered. Report the joint F of the post coefficients (0..+3) and of the pre coefficients. One family of 2 tests (post joint F for A2, A3).

### §15.6 Part G: robustness (not new families)
- **G1:** P1-P3 (a) + state-specific linear trends.
- **G2:** P1-P3 (a) and (b) with ln pet-care (812910) and ln distillery (312140) employment at t-1 in place of A7; zero or missing = missing, as 09; N reported.
- **G3 DML:** Python `DoubleML` 0.11.4, `DoubleMLPLR`, first-differenced data (Clarke & Polselli), outcome dY, treatment dA7(t-1), controls = first differences of CF + DRV + D3 + D6 + D7 (D4 left out: its missing cells would cut the sample to too few states for 5 state folds; logged here, before running) + their first lags + year dummies. Grouped 5-fold by state (folds assigned by state, seed 20261125, 5 repetitions, median aggregation). Learners for both nuisance functions: LassoCV (standardized), RandomForest (500 trees, min_samples_leaf 5), HistGradientBoosting (default), and an ensemble (StackingRegressor of the three with a ridge meta-learner). Reported per learner: theta, SE, 95% CI; next to first-difference OLS (same sample, same controls, year dummies, clustered by state). Caveats written with the table: about 300-400 observations; DML does not fix unmeasured confounders or reverse timing.
- **G4 Oster delta, P1 and P2:** restricted = A7(t-1) + Fang controls + state and year FE; full = all controls; both on the all-controls sample. R-squared = within R-squared (after state and year FE). R_max = 1.3 x R-tilde (full model's within R-squared). delta = beta-tilde (R_max - R-tilde) ... coded from Oster (2019) eq. for delta with beta = 0, with comments; and beta* at delta = 1.
- **G5 coefficient plot (P1):** Fang spec -> + trend -> + year FE -> + t-1 -> + all controls (clustered) -> + state trends -> DML (ensemble). 95% CIs, blue `#2a78d6` points, grey zero line, N per row.

### §15.7 Part H: Georgia
Implied change = P1 and P2 (a) coefficient x Georgia's change in A7(t-1) over the window the model covers (outcome 2018 to 2024; A7 2017 to 2023); 95% CI from the coefficient CI; next to Georgia's actual change in Y1 and Y3 over the same window. Not a forecast. Profile rows for A1, A3, A5, A7: Georgia's level and rank among the 51 areas, 2018 and latest year.

### §15.8 What would count
A real link = a P1-P3 row passing the decision rule, holding in (b) and (c), surviving G1 and not matched by the G2 placebos. Anything else is described as "no detectable association" with its CI.

### §15.9 Deviations logged during the run (2026-11-25)
- **X6 (logged after the first run, before reading the positive-control rows as evidence):** the June 2026 LBNL target sheet (`RPS & CES Targets (%)`) is a multi-block wide layout that no existing builder parses for years before 2015, so the F5 positive control was **not** extended back. It runs on 2020-2025 only (lags 0-5 of the 2015-2025 schedule). This weakens it as a benchmark: Deschenes, Malloy & McDonald use decades of variation.
- **X7 (logged after the first run, after seeing the A7 loadings and the outcome rows; post hoc):** the registered sign rule for A7 ("the first component loads positively", coded as DC jobs per 1,000) produced loadings DC jobs +0.079, commercial sales per capita -0.707, ln commercial - ln residential -0.703. DC jobs carry almost no weight, so the registered A7 rises when commercial load *falls*: the opposite of a "power use" index. **Change:** the sign is set so the loadings sum to a positive number, i.e. A7 rises with commercial load (same rule at the division level in F6). This flips the sign of every A7 coefficient and leaves every SE, p and q unchanged. The registered-sign rows are kept in `results/2026-11-25/fang_focus/tables/ff_results_A7registeredsign.csv`. **Reading consequence:** A7 is in practice a commercial-load index; it is not a data-center index. Reported as such.
- **X8 (post hoc, labelled):** validation also against EPRI's 2023 data-center *share* of state electricity (%EC). A6 and A7 are scale-free (per worker, per capita, ratios) while EPRI MWh is a size measure, so the registered MWh benchmark understates how well a scale-free index could do. The registered MWh rows stay the main validation.
- **X9 (post hoc diagnostic, labelled):** the P1 lead-check sample drops two rows (ND 2024, SD 2024: no 2025 A7 because 2025 data-center jobs are suppressed) and the P1 coefficient moves from 0.012 to 0.228. Added: leave-one-state-out for P1-P3 (a) (`g1b_leave_one_state_out.csv`). Diagnostic only; no test.
- **G5 note:** Part A's ladder was registered for Y1; the G5 plot needs the same steps for Y3 with A7, so those rows are computed under block `G5` (same specs as §15.2 steps A0-A4 and G1).
- **X17 (post hoc note, logged 2026-12-01; not a new regression):** minimum detectable effect (MDE) for the primary tests, computed from the reported 95% CIs. MDE ≈ 2.8 × SE (80% power, two-sided α = 0.05), with SE = (ci_hi − ci_lo) / 3.92. Units are those of the coefficient.

  | Test | Source row (tag) | 95% CI | MDE |
  |---|---|---|---|
  | P2 A7 -> ln ET, (a) all controls | `ff_E_P2-a-all_A7power_Y1_lnET_ALL_A7_power_l1` (`results/2026-11-25/fang_focus/tables/ff_results.csv`) | -0.048, +0.071 | 0.085 log points per index unit |
  | P3 A7 -> ln gas gen, (a) all controls | `ff_E_P3-a-all_A7power_Y5_lnGas_ALL_A7_power_l1` (same file) | -0.080, +0.112 | 0.14 |
  | P1 A7 -> ln wind + solar gen, (a) all controls | `ff_E_P1-a-all_A7power_Y3_lnWS_ALL_A7_power_l1` (same file) | -0.230, +0.254 | 0.35 |
  | P1 A5 (EPRI share) -> ln wind + solar gen, ALL-11b | `ff11b_E11b_P1-a_A5epri_Y3_lnWS_ALL-11b_A5_epri_l1` (`results/2026-11-26/fang_focus/tables/ff11b_results.csv`) | -0.015, +0.035 | 0.036 per percentage point; × 25.6 (Virginia's 2023 share) ≈ 0.91 log points |

  The CIs use t critical values with (clusters − 1) df, so CI width / 3.92 is about 4% above the SE column. MDEs from the SE column are 0.081, 0.13, 0.33 and 0.034. **A7 failed validation (X7, Part C: Spearman 0.16 with EPRI MWh), so the A7 MDEs describe a commercial-load index, not data-center power.** The A5 MDE comes from a single post-period comparison (X10).

### §15.10 Prompt 11b follow-up, logged 2026-11-26 before any 11b model ran
Prompt: `prompts/11b_followup.md`. Driver `code/R/11c_followup.R`; data `econ499r_starter/scripts/build_fang_focus_11b.py`; exports and plots `code/python/11b_exports.py`; DML `code/python/11_dml.py <date> 11b`. Output `results/2026-11-26/fang_focus/`. The prompt numbers its items "X8, X9, ..."; those numbers were already used in §15.9, so 11b uses X10-X16. Everything below was decided after seeing the 2026-11-25 results, so every 11b row is **post hoc** and labelled that way. The 2026-11-25 rows are not changed.
- **X10 (item 1, "post-hoc fix"):** P1-P3 with A5_(t-1) in place of A7_(t-1). A5 = EPRI 2023 data-center share (%) x 1[year >= 2023], levels. At t-1 it is nonzero only for t >= 2024, so with year FE it is identified from 2024 (and 2025 where the outcome and controls exist) against earlier years: a single post-period comparison across states with different data-center shares. 2023+ A5 is missing for AK, AR, DE, MS, VT, WV and DC (not in EPRI's table), so their 2024+ rows drop. Family "primary-A5 (post-hoc fix)", BH over 3. Lead rule: A5_(t+1) in place of A5_(t-1), same sample. A1 (postings) rerun alongside under the same controls. A7 rows from 2026-11-25 stay as they are.
- **X11 (item 2):** D4 is removed from "all controls". The 09d term "2015 gas share x Henry Hub" (`drv_gas_hh`) is already part of the 09d drivers in every all-controls row, so "replace D4 with it" means dropping D4. **It doesn't keep every state:** D3 (NOAA) has no AK or HI, and the 09d drivers have no DC, so the floor is 48 areas, and item 5 removes 16 more. New sets: **ALL-11b** = Fang controls + 09d drivers + D3 + D7 + `dc_incentive` (main, as the prompt asks); **ALL-11b-noD6** (same without `dc_incentive`, 48 areas); **ALL-11b-noD3D6** (without weather and tax break, 50 states). Each is reported with N, and Fang-controls-only runs on each sample.
- **X12 (item 3):** leave-one-state-out for P1-P3 with A5 and with A1, under ALL-11b-noD6 (48 areas). The ALL-11b sample has about 32 areas, so dropping one state there mixes influence with sample loss; ALL-11b LOO is also saved. Flag: |beta(-s) - beta| > SE(beta) of the full-sample estimate in the same spec. `p1_beta_drop_state` in `map_data.csv` = P1 with A5 under ALL-11b-noD6.
- **X13 (item 4):** RPS targets rebuilt for 2000-2025 from the LBNL June 2026 sheet with the rule of `build_side_tables_nov4.py` (larger of "Total RPS" and "Total CES", times 100; states not in the file = 0). Gate: identical to `data/lbnl_rps_targets.csv` for 2015-2025. Generation 2000-2025 from EIA `annual_generation_state.xlsx` (Total Electric Power Industry, as `build_panel.py`); ln wind and ln(wind + solar), zeros missing. Model: Y_st on rps_target lags 0-5, state + year FE, clustered by state, outcome years 2005-2025 (lags reach 2000). Reported: each lag, the sum of lags 0-5 (delta-method SE), and the sum of lags 3-5. "Recovers a positive delayed wind effect" = sum of lags 3-5 > 0 with p < 0.05. Family "poscontrol-2005" (2 tests on the 0-5 sum). Caveat: LBNL's current schedule restates past targets (receipt `lbnl_rps.md`); the pre-2015 values are not vintage-checked. Supersedes the X6 window for this check; the X6 rows stay.
- **X14 (item 5):** `dc_incentives_coded.csv` moved from `data/raw/dc_incentives/` to `data/hand_coded/` (not gitignored); builders read it there. New variable `dc_incentive` = the D6 coding with all years missing for the 16 `confidence = low` states (AL, IA, KS, MA, MS, NE, NY, NC, ND, OK, SC, TN, UT, WA, WV, WY). `D6_taxbreak` (original coding) is kept only for the 2026-11-25 record. Rows rerun (those that use D6): P1-P3 all-controls (all measures, under X11), G1 state trends, G2 placebos (all-controls versions), G3 DML, G4 Oster, H Georgia, F7 event study (adopters now exclude the low-confidence KS, MA, UT).
- **X15 (item 6):** `map_data.csv` and `national_trends.csv` in `results/2026-11-26/fang_focus/`. "Latest" = 2025 except EPRI (2023 only); a suppressed 2025 value stays blank rather than falling back to 2024. Growth % = (latest / 2018 - 1) x 100; blank when the 2018 base is 0 or missing. **ISO rule (data-driven, EIA-860 2025):** each operable generator's nameplate MW is assigned to its plant's balancing authority. A state's ISO is the one among CAISO (CISO), ERCOT (ERCO), PJM, MISO, SPP (SWPP), NYISO (NYIS) and ISO-NE (ISNE) with the most capacity, if ISO capacity is at least 50% of the state's total. Otherwise "SERC-other" if SERC is the state's largest NERC region by capacity, else "none". National totals are blank in any year where a state is missing, and the number of states reporting is given.
- **X16 (record):** `data/ff*.csv` added to `.gitignore`, as for the other derived `data/` tables; `data/hand_coded/` is tracked.

## §16 Finalize: response to the replication review, Dec 2026

Prompt 12 (`prompts/12_finalize.md`), answering `docs/reviews/Empirical_Replication_Review.pdf` (20 pages; local only, PDFs are gitignored). Where the prompt names "Victor", read Shunji (team instruction, 2026-12-02). Run date 2026-12-02; output `results/2026-12-02/finalize/`, tags `fin_...`. **Every model in this section is post hoc:** it was decided after seeing all earlier results and the review. Driver `code/R/12_finalize.R`. Written here before it runs.

### §16.1 Part 2.1: Fang column 6 on the June 2023 SEDS, control variants (display; no BH family)
Base: Step 0's spec (`code/R/11a_step0.R`): ln RETCB (June 2023 vintage, `RETCB_arch2021`) on ln AI postings(t) + ln EPU + ln energy price + ln real GDP + ln population (thousands) + ln EDU, state FE, conventional (iid) SEs, 51 areas, 2018-2021, N 204. Base estimate 0.0348 (p 0.057); Fang's published value is 0.0531, so the gap is 0.0183.
- **(a)** without ln EPU.
- **(b)** ln EPU built from each series in our raw Baker-Davis-Levy file (`data/raw/epu/State_Policy_Uncertainty.xlsx`, monthly, averaged to years in `data/epu_state_annual.csv`). Three series are present: state/local (EPU-S, `epu_state`), national-in-local (EPU-N, `epu_national`) and the composite (`epu_composite`, the base). Rows: EPU-S in place of the composite, EPU-N in place of the composite, and EPU-S and EPU-N together.
- **(c)** GDP in chained 2012 dollars: **not run, file not provided.** `data/raw/bea_archive/` doesn't exist.
- Reported for each row: AI coefficient, SE, p, 95% CI, N, and **share of the gap closed** = (beta_variant - 0.0348) / (0.0531 - 0.0348). Negative means the gap widens. Also shown on the current SEDS for reference.

### §16.2 Part 2.2: lagged controls (over-control check; display, with BH within each block of 3)
Three designs, each in three versions: **(i)** as run, **(ii)** every control at t-1 (lagged within state), **(iii)** as run without contemporaneous GDP and energy price. Version (i) is re-run on the (ii) sample whenever (ii) loses rows, so the comparison is like for like.
- **11b primary (P1-P3 with A5 and with A1):** outcomes Y3 ln wind + solar, Y1 ln ET, Y5 ln gas; AI(t-1); ALL-11b controls (Fang + 09d drivers + D3 weather + dc_incentive + D7); state + year FE; clustered by state; 2018-2024. In (ii), all ALL-11b controls are lagged. D7's lag (restructured x (year - 1 - 2018)) differs from D7 only by a state constant, so state FE make it equivalent. In (iii), lnGDP and lnEP are dropped. Lead rule (09 replacement version) for every row.
- **Fang-bridge final spec (s6-noDC):** ln ET (current SEDS) on ln AI(t-1); Fang's controls (ln EPU, ln EP, ln GDP, ln POP, ln EDU); state + year FE; clustered; no DC. Postings 2019-2024, data-center jobs 2015-2024 (`code/R/04h_fang_test.R`). In (ii), Fang's controls are at t-1. In (iii), lnGDP and lnEP are dropped.
- **H1 baseline (added, answering review item "Simultaneity and over-controlling" directly):** ln_ec, ln_ee, renew_share on ai_dc_per1000_lag1; ctrl4 (ln_gdp_pc, manuf_share, price_c_kwh, pop_growth); state + year FE; clustered; 50 states, 2015-2025; `load_panel()` winsorizing. In (ii), ctrl4 is at t-1, which loses 2015 (N 500), and (i) is re-run on 2016-2025. In (iii), ln_gdp_pc and price_c_kwh are dropped.
- **Reading rule:** a version changes the reading only if a row reaches q < 0.10 within its block of 3 and passes the lead rule. Otherwise it is "unchanged".

### §16.3 Part 2.3: placebo sample sizes (data lookup, no model)
Checked 2026-12-02 from `data/raw/bls/placebo/qcew_{2018..2021}_{812910,312140}.csv` (state rows, private ownership). Pet care: 2 state-years suppressed (disclosure code N: DC 2020, HI 2020) -> N 202. Distilleries: 63 of 204 suppressed -> 141 cells; 6 states then have a single usable year (AL, AK, DE, GA, KS, RI), and fixest removes those singletons under state FE -> N 135 (43 states counted before removal). No cell is a reported zero; every drop is suppression.

### §16.4 Part 5: side data
- Queued Up: `data/raw/lbnl_queued_up/` doesn't exist, so the exploratory row is **not run**. Listed under limitations and future work.
- Epoch AI: coverage only (sites, states, years), from `data/epoch_ai_campuses_by_state.csv` and its raw file. No model.

### §16.5 Deviations and notes logged during the run (2026-12-02)
- **Gate:** the "as run" rows reproduce the logged values exactly: A5 P1 +0.0096, bridge postings -0.0479 and DC jobs -0.0567, H1 -0.0016 / +0.0022 / -0.0101. Fang col. 6 base 0.0348.
- **H1 lead:** AI(t+1) = `jobs_lead1` from `main_panel()` (09 convention: next year's data-center jobs per 1,000, winsorized 1/99 pooled), the same lead as the 09 and 11 lead rules.
- **Sample effects:** lagged controls cost no rows in the 11b (2018-2024) or postings-bridge (2019-2024) samples, because every control exists from 2016. They cost 2015 in the DC-jobs bridge (N 500 -> 450) and in H1 (N 550 -> 500); version (i) is re-run on those samples (`i-asrun-lagsample`).
- **Result files:** `results/2026-12-02/finalize/part2_fang_col6_epu.csv`, `part2_lagged_controls.csv`. No row changes a reading (`changes_reading` all FALSE).
- **Sample labels:** each row's `sample` is the actual area count and year range of the data it ran on (for example H1 with lagged controls is `50s2016_2025`).
- **16.1 outcome:** no EPU variant closes the gap to Fang's 0.0531; share closed runs from -24% (state EPU) to +12% (national EPU). (c) not run: file not provided (`data/raw/bea_archive/` absent).
- **Part 3 (reporting only, no estimation):** `code/python/12_part3_tables.py` writes `part3_reporting.csv` and `part3_fang_subgroups.csv`. Two quantities are derived rather than read: the SDM beta and theta intervals use SEs recovered from the stored ML p-values (normal), and the H1 state-trends interval uses t(0.975, 49) times the stored clustered SE.
- **BH family sizes as run:** by type m = 36 (18 outcomes x 2 AI measures; log geothermal generation failed), impact m = 30 (15 x 2), index m = 136 per sample (4 index versions x 34 outcomes). The review's "about 42-43" for by type counted lead-check rows, which are not in the family.

## §17 Prompt 13: audit fixes and final tests, Dec 2026 (every row post hoc (13))

Prompt: `prompts/13_final_tests.md` (master) with run sheet `prompts/13_RUN.md`. Run date 2026-12-02; output `results/2026-12-02/final_tests/`, method tags `f13_...`. **Every model in this section is post hoc** (decided after all earlier results, the Dec 2 audit and its trial runs) and every result row carries "post hoc (13)". Written here before any F13 model runs, except the Part 1 checks in X13-1. Run log `docs/2026-12-02/final-tests-run-log.md`.

### §17.0 Shared rules
- **Drivers:** `code/R/13a_fixes.R` (Part 1), `code/R/13d_wooldridge.R` (F13-H; runs first, gate below), `code/R/13b_final_tests.R` (F13-A, B, C, D, E, G), `code/R/13c_advanced.R` (F13-F). Each takes `--date YYYY-MM-DD`, checks its inputs and sources `code/R/09_common.R` (which loads `code/R/load_panel.R`). Data: `econ499r_starter/scripts/build_final_tests_data.py` and `build_f13_epoch_treatment.py` (receipts `data/receipts/f13_*.md`, `lbnl_queued_up.md`).
- **Base panel:** `results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv` (51 areas × 2015-2025; A1, A2, A5, A7, Fang controls, drivers, weather, D6, D7 as built in prompt 11/11b), merged with `data/f13_*.csv`.
- **AI measures:** A1 = ln AI job postings (Stanford AI Index), **primary**. A2 = ln private 518210 jobs (unadjusted); A2a, A2b, A2c = NAICS-2022 variants (receipt `f13_jobs_variants.md`: a = 2022 dropped; b = state excess 2021→2022 jump removed from 2022 on; c = campus-county jobs). A5 = EPRI 2023 share (%) × 1[year ≥ 2023]. A7 = power index (X7 sign; a commercial-load index). Secondary measures in F13-A and F13-B: A2b, A5, A7.
- **Timing:** AI at t−1, controls at t. State and year fixed effects. SEs clustered by state.
- **Control sets:** CF = Fang's controls (ln EPU composite, ln energy price, ln real GDP, ln population, ln EDU). **ALL-13 (main)** = CF + 09d drivers (rps_target, drv_solar_lcoe, drv_wind_lcoe, drv_solar_itc, drv_wind_ptc, drv_gas_hh) + D3 weather (ln HDD, ln CDD, PDSI) + **ln gas price to power plants with the division fill (`lnGasP_fix`, Part 2.3)** + D7 (restructured × trend). D6 (tax break) is left out because its usable coding (`dc_incentive`, X14) loses 16 low-confidence states, and the audit asks for all states the data allow. ALL-13 covers 48 areas (D3 has no AK, HI; drivers have no DC). **OLD** (reported beside every main row, not in BH) = prompt 11's "all controls" (CF + drivers + D3 + state-only ln gas price + D6_taxbreak + D7), about 33 areas.
- **Window:** outcome years 2018-2024 (energy price and EDU end in 2024; A1 starts 2018, so A1(t−1) rows start in 2019). N and the number of states are reported on every row.
- **Estimators:** shares and logs by OLS (`fixest::feols`). **Level outcomes with zero years** (MW added, generation MWh by fuel, cumulative battery MW, planned MW) use **Poisson PPML** (`fixest::fepois`, same fixed effects, clustered by state) as the main estimator; log-OLS on positive values and OLS on MW per 1,000 MW of 2015 capacity are reported beside (not in BH). PPML coefficients are semi-elasticities (×100 ≈ % per unit of AI).
- **Multiple testing:** Benjamini-Hochberg within each family named below, over its `status = ok` rows.
- **Lead rule (unchanged):** for regression rows, AI(t+1) in place of AI(t−1) on the same sample; pass if |lead| < 0.5·|lag| and lead p ≥ 0.10. For event-study designs (F13-D, F13-E, fect, synthdid) the "lead" is the mean of the event-time coefficients two and three periods before the reference period (or the in-time placebo stated below), with the same pass rule. A row with no definable lead cannot be a finding.
- **Finding** = BH q < 0.10 within the family **and** the lead rule. Nothing else is called a finding.
- **MDE:** 2.8 × SE with SE = (CI width)/3.92 (X17 convention; 80% power, two-sided 5%). **MDE/λ:** MDE divided by the F13-H1 attenuation factor λ at 10% noise for the row's AI measure (and at the NAICS-2022 step for jobs variants); shown as "not bounded" when λ ≤ 0.
- **Packages:** did, fect, gsynth, quantreg, fwildclusterboot installed 2026-12-02. HonestDiD, synthdid and brms are being installed; if any is still unavailable when its rows run, those rows get `status = FAILED` with the reason, and **no substitute method is used**.
- **Queued Up was not obtained** (`data/receipts/lbnl_queued_up.md`): queue outcomes (requests in MW and counts, withdrawals) are dropped from F13-C, F13-D, F13-E and F13-G, as the run sheet directs.

### §17.1 Part 1 (no BH family)
Verification (`verify.csv`) and Part 1.4: Fang column 6 (June 2023 SEDS, state FE, iid SEs, N 204) with the composite EPU aggregated as annual median, December value, and mean of monthly logs; report the move in β. **X13-1 (deviation, logged 2026-12-02):** `13a_fixes.R` ran before this section was written, following the run sheet's step order (Part 1 before §17). Prompt 13's "done when" asks for §17 before the first 13* driver. The only new estimates it produced are the three Part 1.4 rows, whose specification was fixed by the prompt text before the run. Results: +0.0360, +0.0364, +0.0378 vs +0.0348.

### §17.2 F13-H Wooldridge checks (runs first; `13d_wooldridge.R`)
- **Gate (STOP POINT B):** B0 baseline = feols(Y1 ln ET ~ AI(t−1) + CF | state + year, cluster state), 51 areas, 2018-2024. Must give A1 −0.0496 (p 0.094, N 306) and A2 −0.0259 (p 0.664, N 357) to 3 decimals, and the attenuation shares 0.134 (A1) and 0.510 (A2). Otherwise stop.
- **H1 attenuation (eq. 9.36; display, no BH):** for A1, A2, A2a, A2b, A2c, A5, A7, on each measure's B0 Y1 sample: within variance = variance of AI(t−1) after state FE; r* = residual of AI(t−1) after state FE, year FE and CF; share = var(r*)/within. λ(p) = max(0, 1 − p·within/var(r*)) for p = 10%, 25%, 50%. For jobs (A2 and variants) also λ for the measured NAICS step, with the noise variance computed as in the audit's run (the variance the state-specific 2021→2022 excess jump adds over the sample). The audit's definitions are reproduced first; λ feeds every family's MDE/λ.
- **H2 quantile regression on yearly changes (family F13-H2, BH over 6):** Δ ln(wind + solar generation) on ΔAI(t−1), ΔCF and year dummies, τ = 0.25, 0.50, 0.75, for A1 and A2 (`quantreg::rq`). Inference: state-cluster bootstrap, 999 draws, seed 499; percentile 95% CI; p from the bootstrap SE (normal); the number of non-converged draws is reported. Lead: ΔAI(t+1) in place of ΔAI(t−1) **on the same sample as the lag**. The τ = 0.25 A1 row is labeled **"seen in the audit before registration"** (audit −0.087 [−0.176, −0.007]) and cannot count as a confirmation of itself.
- **Dropped after the audit's trial run (not run):**
  - Long-run propensity (Ch 10.2): duplicates F1 (paper_numbers row 82).
  - Mundlak/CRE (Ch 14.3): β equals the FE estimate; γ has p 0.30-0.93.
  - AI × time-constant moderators (Ch 14.3): 4 of 10 passed BH but every one failed the lead rule, the same pattern as F3 rows 85-86.
  - Lagged outcome with Anderson-Hsiao IV (Ch 15): T = 6-7 per state.
  - Tax-break DiD (Ch 13): low-confidence coding; F13-E covers the design.

### §17.3 F13-A by fuel (`13b_final_tests.R`)
- **Main family F13-A (A1, ALL-13; BH over 17):** for each fuel f ∈ {wind, solar, hydro, biomass (wood + other biomass), geothermal}: (1) share of in-state generation (OLS); (2) generation MWh (PPML; log-OLS on positive beside); (3) MW added (PPML on MW, EIA-860M Operating + Retired sheets; OLS on MW per 1,000 MW of 2015 capacity beside). Batteries: (4) cumulative battery MW (PPML; log-OLS on positive beside); (5) battery MW added (PPML; per-1,000 OLS beside). 5 × 3 + 2 = 17 tests. Each with the lead rule and an OLD-sample row and a CF-only full-sample row beside.
- **Secondary families:** the same 17 tests with A2b, with A5, and with A7: three families, BH over 17 each.
- **Re-tests (family F13-A-retest, BH over 5):** (R1a) the Nov 7 row "postings → ln wind generation −0.0477 (q 0.086)" (09 main spec: AI postings per 1,000 workers (t−1), ctrl4, winsorized 1/99, 50 states, 2015-2025, `ln_gen_wind`) with state linear trends; (R1b) the same row with campus-county jobs (A2c, t−1) in place of postings. The original row is re-run first as a gate (must give −0.0477). (R2a, R2b, R2c) data-center jobs(t−1) → ln wind + solar (Y3), CF, two-way FE, 2018-2024, with jobs variants a, b, c. The unadjusted version is re-run first (audit +0.4735, p 0.029, N 356; lead +0.216, p 0.192) and reported beside, not in the family (it is the same signal as paper_numbers row 82).

### §17.4 F13-B energy as a whole
- **Family F13-B (A1, ALL-13; BH over 11):** ln commercial sales per person; ln total sales per person; ln total generation; gas generation MWh (PPML); gas share; coal share; retail price residential, commercial, industrial (cents/kWh; **ln energy price is dropped from the controls for these three**, as X2 did for ctrl4); ln power-sector CO2; net imports. Lead rule, OLD row and CF row beside each.
- **Secondary families:** A2b, A5, A7 (BH over 11 each).
- **Relevance check (family F13-B-relevance, BH over 4):** 09 relevance spec (ln commercial sales per person on data-center jobs per 1,000 (t−1), ctrl4, 50 states, 2015-2025, winsorized), pooled; and one model with AI + AI × 1[VA] + AI × 1[TX] + AI × 1[GA], reporting each state's slope (AI + interaction) with a lincom SE. Lead rule: the same models with AI(t+1). Repeated with A2b (t−1), CF, 2018-2024 as a side block (not in BH).

### §17.5 F13-C leading indicators
Queue outcomes dropped (not obtained). From the archived EIA-860M files (Jan 2018 to Oct 2026, 105 months): by state × fuel (solar, wind, battery, gas) × calendar year, (1) **new planned MW** = nameplate MW of generators appearing in a month's Planned sheet for the first time, summed over the year; (2) **new cancellations** = MW appearing in the "Canceled or Postponed" sheet for the first time (the withdrawal analogue); (3) **planned stock** = Planned-sheet MW in the December file. The first archive month (Jan 2018) has no "new" values, so outcome years for (1) and (2) start in 2019.
- **Family F13-C (A1, ALL-13, PPML, outcome years 2019-2024; BH over 12):** 3 outcomes × 4 fuels. Lead rule; OLD row beside.
- **Pre-2022 placebo window (family F13-C-pre, BH over 12):** the same 12 tests on outcome years 2019-2021 only. A placebo row is never a finding.

### §17.6 F13-D triple difference by fuel
Panel state × fuel × year, fuel ∈ {solar, wind, battery} (renewable) and gas; years 2015-2025; outcome MW added (EIA-860M). Queue MW dropped (not obtained).
`Y_sft = θ·(Exposure_s × Post_t × Renewable_f) + μ_st + λ_sf + τ_ft + ε_sft`, Post = 1[year ≥ 2023], PPML (main), clustered by state; OLS on MW per 1,000 MW of 2015 capacity beside.
- **Family F13-D (Exposure = EPRI 2023 share, %; BH over 4):** θ pooled (all three renewables vs gas) and by fuel (solar vs gas, wind vs gas, battery vs gas; each on the two-fuel sub-panel). States without an EPRI value (AK, AR, DE, MS, VT, WV, DC) drop.
- **Check family F13-D-postings (BH over 4):** Exposure = A1 postings growth 2018-2021 (ln 2021 − ln 2018; two different editions, noted).
- **Event study:** Exposure × Renewable × 1[year = k], k = 2015..2025 except 2022 (reference). Lead for the rule = mean of k = 2020, 2021 (Wald). HonestDiD bounds in F13-F.

### §17.7 F13-E staggered DiD
- **Treatment:** first year a state has an Epoch AI campus with ≥ 100 MW facility power (`data/receipts/f13_epoch_treatment.md`; written before any F13-E model). Cohorts inside the window: 2023 (IA, NV), 2024 (VA, NE, TN, OH, OR), 2025 (AZ, IN, MS, TX, GA, UT). **Control: never-treated states** (no Epoch campus reaching 100 MW at any listed date); states with 2026+ dates are excluded from the main sample. County/utility treatment not built (receipt explains).
- **Outcomes (7):** MW added per 1,000 MW of 2015 capacity for solar, wind, battery, gas; generation shares of wind, solar, gas. Years 2015-2025, no covariates (CF ends 2024 and would drop the 2025 cohort's only post year).
- **Family F13-E (Callaway-Sant'Anna, `did::att_gt`, never-treated control, universal base period, simple ATT aggregation, multiplier bootstrap clustered by state; BH over 7).** Lead = mean of dynamic ATT at e = −3, −2.
- **Sun-Abraham (`fixest::sunab`, state + year FE, cluster state):** the same 7 outcomes, aggregated ATT; family F13-E-SA, BH over 7. Lead = mean of e = −3, −2.
- **Check (not in BH):** CS with not-yet-treated controls, 2026+ states included as controls.

### §17.8 F13-G market signals (descriptive and event study; no causal claim)
Data: `data/raw/markets/` (price-return indexes; receipt `markets_fred.md`). Daily log returns. Market = Nasdaq US Benchmark (NQUSB). Sectors = the other 21 index series (19 Nasdaq US Benchmark sector indexes, Clean Edge Green Energy, PHLX Semiconductor).
- **Reproduce first:** the audit tables `index_change.csv`, `ai_news_event_days.csv`, `ai_factor_loadings.csv`.
- **Event study (families F13-G-event-<date>-<window>, BH across sectors):** events 2022-11-30, 2023-05-25, 2024-09-20, 2025-01-27 (no others). Market model r_i = a + b·r_m on the 250 trading days ending 30 trading days before the event. AR on day 0; CAR [0,+1] and [−1,+1]; t = CAR / (σ̂_ε √L). 4 events × 3 windows = 12 families.
- **Loadings and break (family F13-G-chow, BH across sectors):** r_i − r_m on (r_semi − r_m) where r_semi is the semiconductor series that reproduces the audit's loadings (NQUSB semiconductors or SOX; chosen by reproduction, recorded). Split 2018-01-01..2022-11-30 vs 2022-12-01..end; Chow test = interaction with a post dummy, Newey-West SEs (10 lags). Rolling 250-day loadings plotted (descriptive).
- **Lead-lag (display, no BH):** monthly log change of {Utilities, Alternative Electricity, Clean Edge Green Energy, Semiconductors, Technology} vs monthly physical series {U.S. MW added by month for solar, wind, battery, gas (EIA-860M operating month); utility industrial production (log change); electricity CPI (log change)}, at leads/lags k ∈ {−6, −3, 0, +3, +6} months, 2018-01 to 2026-09; slope and Newey-West (6 lags) SE from regressing the physical series on the index change at k. Queue requests dropped (not obtained).
- No lead rule applies; nothing in F13-G is called a finding.

### §17.9 F13-F advanced robustness (`13c_advanced.R`, last)
**Base designs (6):** P1 ln wind + solar (Y3), P2 ln ET (Y1), P3 ln gas generation (Y5), each with A1(t−1), ALL-13, 2018-2024; and the H1 baseline: ln_ec, ln_ee, renew_share on data-center jobs per 1,000 (t−1), ctrl4, 50 states, 2015-2025 (`load_panel()`). The base rows are re-run as reference rows (no BH).
- **(F1) Interactive FE, `fect` (method "ife", r chosen by cross-validation over 1-3):** binary treatment = 1[EPRI 2023 share ≥ 75th percentile of the 44 listed states (5.435%)] × 1[year ≥ 2023]; covariates CF (P rows) or ctrl4 (H1 rows); bootstrap SEs (200 draws, by state). Lead = fect placebo test (placebo periods −2..0 before 2023).
- **(F2) Synthetic DiD, `synthdid`:** Virginia and Georgia separately, treated from 2023; donors = F13-E never-treated states with a complete outcome series; placebo SEs. Lead = in-time placebo (fake treatment 2021 on 2015-2022 data). 2 × 6 = 12 rows.
- **(F3) Common correlated effects, `plm::pcce` (pooled, CCEP):** y on AI(t−1) only (with T = 6 the cross-section averages of all ALL-13 controls would exceed the time dimension, so controls are left out and the averages of y and AI absorb common factors). Lead: AI(t+1) in place.
- **(F4) Negative-control adjustment:** add ln pet-care (812910) and ln distillery (312140) jobs at t−1 as controls; report β_AI and β_AI − β_pet, β_AI − β_dist (lincom, clustered). Lead: AI(t+1) in place.
- **(F5, F6) Region-by-year effects:** census division × year FE; RTO × year FE (`data/ff11b_iso.csv`, `iso` column; "none" and "SERC-other" are their own groups). Lead: AI(t+1) in place.
- **(F7) HonestDiD** (relative magnitudes, M̄ ∈ {0.5, 1}; robust 95% CI for the average post-period effect) on every event study: F13-D (EPRI, pooled and by fuel) and F13-E (CS, 7 outcomes). Display, no BH.
- **(F8) Local projections:** y(t+h) − y(t−1) on AI(t) + controls at t (CF for P rows, ctrl4 for H1), state + year FE, clustered, h = 0..5. Own family F13-F-LP (BH over all LP rows). No lead rule, so no LP row can be a finding.
- **(F9) Bayesian partial pooling, `brms`:** y ~ AI(t−1) + controls + year dummies + (1 + AI(t−1) | state), brms default priors, 4 chains × 2,000 iterations, seed 499; report the population slope and list states whose 95% posterior interval for their own slope excludes zero. Display.
- **(F10) Alternative inference on the base rows:** wild cluster bootstrap p (`fwildclusterboot::boottest`, 9,999 draws, Webb weights, seed 499); Conley SEs with 500 km and 1,000 km cutoffs (state land centroids, `data/out/state_centroids_land.csv`). Display beside the base rows.
- **Not run:** errors-in-variables IV (jobs instrumented by postings and the reverse). It needs both proxies to measure the same thing with independent errors (Wooldridge 15.4); postings track hiring and jobs track hosting payroll, so the exclusion fails. Appendix note only.
- **Family F13-F (BH):** all ok rows of F1-F6 (the AI coefficient, or the ATT for F1-F2). F7-F10 are display or their own family as stated.

### §17.10 Reporting
paper_numbers rows from 211 on (`code/python/paper_numbers.py`, rows 1-210 unchanged); `13_summary.md` with one table per family (estimate, CI, p, q, lead, N, states, MDE, MDE/λ, pass/fail); explorer exports; one figure per family; wording fixes. All rows reported, significant or not.

### §17.11 Deviations logged during the run (2026-12-02)
- **X13-2 (F13-H1, logged after the gate run, before any new F13 row was read):** the audit's NAICS-2022-step noise variance (0.0022299, λ 0.892) could not be reproduced exactly. Candidate definitions on the A2 B0 sample (N 357) give 0.00237 (persistent step from AI year 2022, net of state FE; λ 0.886), **0.00219 (net of state and year FE; λ 0.894)**, 0.00214 (also net of CF; λ 0.897), and 0.0013-0.0014 for a one-year step. The table uses the bold definition, the closest. The registered stop items (rows 22 and 26; shares 0.134 and 0.510) reproduce exactly; the step λ is shown with the audit's 0.892 beside it and is not a stop item.
- **X13-3 (F13-G reproduction, note):** the audit's event-day returns (84 of 84) and index changes (42 of 42 with values; 2 series start after 2018) reproduce exactly. Its loadings on (semiconductors − market) are matched best by r_i on r_m and (r_semi − r_m) with the Nasdaq US Benchmark semiconductor index, but only to within 0.01 with log returns (15 of 38 at 3 decimals) and about 0.002 with simple returns; the audit's exact window or return definition is not recorded. The Chow family F13-G-chow uses the registered form (r_i − r_m on r_semi − r_m, log returns, semiconductor series NQUSB 10102010 chosen by reproduction); the form that reproduces the audit (r_i on r_m and r_semi − r_m) is reported beside it as a display block (F13-G-chow-withmarket). A first run had used the audit form for the family; it was replaced before any F13-G result was written up. `f13g_reproduce_audit.csv` lists every comparison.
- **X13-4 (F13-F10, implementation):** `fwildclusterboot` 0.14.3 fails on fixest 0.14.2 model objects ("non-numeric argument to binary operator"). The wild cluster bootstrap is run on the identical model fitted with `lm` and state and year dummies (the AI coefficient matches the fixest fit to 1e-8); package, draws, weights and seed are as registered. F1 (fect) could not run for P1-P3: on 2018-2024 the treated states have 5 years before 2023, and fect's cross-validation needs min.T0 + cv.nobs = 8; those three rows are FAILED with that reason (the defaults were not changed).

#### Prompt 13b deviations (2026-12-02; all written **after seeing the prompt 13 results**, in answer to an audit of that run; post hoc)
- **X13-5 (PPML support rule, post hoc):** for every PPML row (F13-A, B, C, D) record (a) states with a nonzero outcome in the estimation sample, (b) nonzero observations, (c) observations `fixest` removed through `fixef.rm = "perfect_fit"` (fixed-effect groups whose outcome is all zero), (d) convergence (`convStatus`) and any warning raised during the fit. A row is `insufficient_support` (kept in the CSV and summary, `finding = FALSE`) if (a) < 10, (b) < 30, the fit did not converge, or `fixest` warned during the fit. Interpretation fixed before the rerun: `fixest` 0.14.2 has no regressor-separation check; its only separation handling is (c), which is the standard PPML treatment and occurs in most rows, so (c) is recorded but does not by itself flag a row. The number of rows a literal reading of (c) would flag is reported beside. Every row with |estimate| > 10 is listed for review. BH q-values are not recomputed (families stay as registered).
- **X13-6 (planned wind timing check, post hoc):** F13-C `new_planned_mw-wind` (A1, PPML, ALL-13) re-estimated on pooled 2019-2024 with A1(t−1) and A1(t−1) × 1[year ≥ 2022], state + year FE, clustered by state; the interaction is reported. If it is not significant at 5%, the row is worded "an association present before the AI period, not specific to it". The pre-2022 placebo row is shown beside it in `13_summary.md`.
- **X13-7 (global multiple-testing view, display only, post hoc; not a decision rule):** one BH across all eligible main rows (`role == main`, `status == ok`; excluding display, F13-F-LP and F13-G families, and rows flagged by X13-5). Rows with global q < 0.10 that also pass the lead rule are listed. Family-level findings are unchanged by this view.
