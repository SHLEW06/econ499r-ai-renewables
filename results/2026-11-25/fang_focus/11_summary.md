# Prompt 11 summary: Fang-focused retest (run 2026-11-25)

Pre-registered in `EXPERIMENTS.md` §15 (commits e406075, eacb4e5) before the models ran. Deviations X6-X9 are in §15.9; X7-X9 came after seeing results and are labelled post hoc. Tables: `tables/`; figures: `figures/`; notebook `notebooks/11_fang_focus.ipynb`; run log `docs/2026-11-25/fang-focus-run-log.md`. Everything below is an association.

**Spec unless stated:** Fang's log form, 50 states + DC, 2018-2024, AI at t-1, year FE, SEs clustered by state. "All controls" = Fang's controls (EPU, energy price, GDP, population, EDU) + the 09d drivers (RPS, resource x LCOE, resource x ITC/PTC, gas share x Henry Hub) + D3 weather (HDD, CDD, PDSI) + D4 gas price to power + D6 data-center tax break + D7 retail choice x trend.

**Not run, and why:**
- D5 (party control): NCSL needs a login, Ballotpedia refuses scripts, and Wikipedia encodes party only by colour.
- Y7 (Queued Up): no hand download.
- RPS targets before 2015: the LBNL sheet's layout isn't parsed (X6).

**Sample warning:** D4 is withheld for 13-27 areas a year, so every all-controls row has 33 areas (N = 204). Each is paired with the Fang-controls row on the same sample.

## Step 0
| Check | Ours | Expected |
|---|---|---|
| Fang col. 6, June 2023 SEDS | 0.0348 (p 0.057) | 0.0348 (0.057) |
| Fang col. 6, current SEDS | -0.0188 (p 0.317) | -0.0188 (0.317) |
| + linear trend (June 2023) | -0.0419 (p 0.121) | -0.0419 (0.121) |
| Pet-care placebo | 0.298 (p 0.003) | 0.298 (0.003) |

**Reading:** all four reproduce exactly, so the run went ahead. The predictions were written and committed before anything else ran.

## Part A: Fang extended to 2018-2024 (`tables/t_bridge.csv`)
| AI measure | Fang col. 6 | + trend | + year FE | t-1 | clustered | lead (in place of lag) |
|---|---|---|---|---|---|---|
| A1 ln postings | -0.025 (p 0.048) | -0.032 (0.036) | -0.060 (0.002) | -0.050 (0.007) | -0.050 (0.094) | -0.053 (0.14) |
| A2 ln DC jobs | -0.033 (0.35) | -0.032 (0.38) | -0.031 (0.39) | -0.026 (0.44) | -0.026 (0.66) | +0.008 (0.91) |
| A7 power index | +0.038 (0.011) | +0.038 (0.011) | +0.036 (0.019) | +0.034 (0.076) | +0.034 (0.15) | +0.042 (0.050) |

N = 357 (306 for postings at t-1); dropping EDU changes nothing material. The postings break is flagged: vendor changes in 2019 and 2022, and each year 2022-2025 comes from a different AI Index edition (`data/receipts/ai_index.md`).

**Reading:** with seven years, Fang's own spec gives a *negative* postings coefficient, not +0.035. It stays negative through the bridge, and the lead is as large as the lag, so it fails the lead rule. Postings track where renewables were heading, not the reverse. Data-center jobs are null at every step. The power index is positive without clustering, but its lead (+0.042) is larger than its lag in the same sample, so it is timing or selection, not a delayed effect.

## Part C: do the measures capture AI power use? (`tables/c_validation_spearman.csv`, `c_index_loadings.csv`)
| Measure | EPRI MWh | PNNL facilities | Anthropic Usage Index | BTOS AI use |
|---|---|---|---|---|
| A1 ln postings | 0.51 | 0.59 | 0.60 | -0.34 |
| A2 ln DC jobs | 0.62 | 0.66 | 0.49 | -0.39 |
| A3 ln commercial sales | 0.60 | 0.63 | 0.29 | -0.53 |
| A4 com - res | 0.16 | 0.30 | 0.34 | 0.20 |
| A6 tool index | 0.31 | 0.44 | 0.69 | -0.05 |
| A7 power index | 0.16 | 0.17 | 0.04 | 0.04 |

N = 44 (EPRI), 46 (PNNL), 51 (Anthropic), 49 (BTOS). A6 loads 0.71/0.71 and explains 78% of the variance. **A7 loads 0.71 on commercial sales per capita, 0.70 on com - res, and only -0.08 on DC jobs per worker (52% of the variance).** Under the registered sign rule it pointed the wrong way, so X7 flipped it; only the signs change.

**Reading:** size measures (DC jobs, commercial sales, postings) line up with data-center size at about 0.5-0.6. The pre-registered A7 is not a data-center index: it is commercial load intensity, and it correlates 0.16 with EPRI MWh (0.30 with EPRI's share, X8). Prediction check: postings are weaker than commercial load against EPRI, but only slightly (0.51 vs 0.60). Postings line up best with the Anthropic Usage Index, so they measure AI use and talent, not power. Largest postings-vs-EPRI rank gaps: ND, NE, WY, IA, OR (hosting, few AI jobs) and MD, MA, MI, FL (the reverse).

## Part E: primary tests (family "primary", 3 tests; `tables/t_primary.csv`, `figures/e_primary_forest.png`)
| Test | (a) all controls | 95% CI | q | (b) Fang controls, full sample | (c) no energy price | Lead rule (lag / lead) |
|---|---|---|---|---|---|---|
| P1 A7 -> ln wind + solar gen | +0.012 (p 0.92) | -0.23, +0.25 | 0.92 | -0.036 (0.82, N 356) | +0.007 (0.96) | +0.23 / +0.04 |
| P2 A7 -> ln ET | +0.011 (p 0.70) | -0.05, +0.07 | 0.92 | +0.034 (0.15, N 357) | +0.010 (0.73) | +0.06 / +0.02 |
| P3 A7 -> ln gas gen | +0.016 (p 0.74) | -0.08, +0.11 | 0.92 | +0.079 (0.33, N 350) | +0.019 (0.70) | -0.04 / -0.02 |

Postings (A1) in place of A7, all controls: P1 -0.12 (p 0.28), P2 -0.022 (0.57), P3 +0.006 (0.89), N = 175.

**Reading:** none of the three is near significance, in any version, with either AI measure. The CIs rule out large effects on ET (P2: below +0.07 log points per index unit) but not on wind + solar (P1 runs to +0.25). P1 is fragile: the lead-check sample drops ND and SD 2024, and the coefficient jumps to +0.23. Leave-one-out (X9, post hoc) puts P1 between -0.11 (without VA) and +0.36 (without ND). Side rows: renewable share (mechanical risk with A7) -0.011 (0.35). Coal retired MW -107 per index unit (p 0.084, Fang controls + drivers). Delayed coal retirements null (21 events in total).

## Part F: why-no-effect families (exploratory)
| Family | Tests | Smallest q | q < 0.10 | Passes the lead rule |
|---|---|---|---|---|
| F1 delays (sum of t..t-3) | 9 | 0.56 | 0 | — |
| F2 tool vs power | 6 | 0.65 | 0 | — |
| F3 saturation | 8 | <0.001 | 2 | 0 |
| F4 batteries | 4 | 0.48 | 0 | — |
| F5 policy channel | 4 | 0.19 | 0 | — |
| F5 RPS positive control | 2 | 0.024 | 1 (wrong sign) | n/a |
| F6 census divisions | 2 | 0.62 | 0 | — |
| F7 tax-break first stage | 2 | 0.30 | 0 | — |

**F1 delays (`figures/f1_distributed_lags.png`):** no cumulative effect. The largest is DC jobs on wind + solar (+0.51, p 0.071, q 0.56), carried by t-1. There is no lag-2/3 build-up, so the "slightly positive at lags of 2-3 years" prediction isn't borne out. Postings lags run only 2021-2024 (N = 204).

**F2 tool vs power:** the signs do split. The tool index is negative on ET (-0.038, p 0.11) and on wind + solar (-0.027), while the power index is positive (+0.023, +0.11). Every term's CI spans zero, so the split is a pattern, not a result.

**F3 saturation:** two rows have q < 0.10, and both fail the lead rule. Postings x CA/TX on ET: lag +0.21, lead +0.23. Postings x high 2018 renewable share on wind + solar: lag -0.21, lead -0.26. CA/TX is two states, so its SEs are unreliable anyway.

**F4 batteries:** complements in sign only. New solar on last year's batteries is +0.14 (p 0.35); batteries on last year's new solar, +0.08 (p 0.27). No negative surprise, and no evidence either. A7 doesn't predict batteries (-2.3, p 0.36).

**F5 policy and positive control:** AI doesn't predict stronger later mandates (postings -> RPS at t+1: -3.1 points, p 0.049, q 0.19, wrong sign for the story). **The positive control fails:** RPS lags 0-5 sum to -0.013 for ln wind (q 0.024) and -0.014 for wind + solar (n.s.). So the panel does *not* recover Deschenes, Malloy & McDonald's delayed wind effect. On 2020-2025 alone (X6), our TWFE specification does not recover the known delayed wind effect, which limits what a null on AI can mean.

**F6 divisions:** pooling to 9 census divisions (out-of-state buying) gives P1 +0.14 (p 0.45) and P2 +0.04 (p 0.62), N = 63.

**F7 tax breaks:** 15 in-sample adopters (7 coded with low or medium confidence). DC jobs rise after adoption (+0.19 by year 3, p 0.014), but the joint post F is 1.76 (p 0.15). Commercial sales have significant pre-trends (F 5.36, p 0.008). That makes it a weak, noisy first stage, so no IV.

## Part G: robustness
| Check | P1 wind + solar | P2 ET | P3 gas |
|---|---|---|---|
| (a) all controls | +0.012 (0.92) | +0.011 (0.70) | +0.016 (0.74) |
| G1 + state trends | -0.041 (0.56) | -0.023 (0.45) | +0.030 (0.57) |
| G2 pet-care (t-1), all controls | +1.29 (0.006) | +0.22 (0.29) | -0.14 (0.58) |
| G2 distillery (t-1), all controls | -0.06 (0.53, N 136) | +0.17 (<0.001, N 136) | -0.12 (0.012, N 136) |
| G3 FD-OLS (N 336, 48 states) | -0.085 (0.17) | +0.002 (0.89) | +0.103 (0.25) |
| G3 DML lasso | -0.046 (0.41) | +0.006 (0.58) | +0.097 (0.27) |
| G3 DML random forest | +0.003 (0.96) | +0.010 (0.46) | +0.076 (0.42) |
| G3 DML boosting | +0.000 (1.00) | +0.004 (0.69) | +0.084 (0.35) |
| G3 DML ensemble | -0.021 (0.71; CI -0.13, +0.09) | +0.006 (0.54; CI -0.013, +0.026) | +0.083 (0.37; CI -0.10, +0.27) |
| G4 Oster delta (beta = 0) | 0.44; beta* (delta = 1) = -0.014 | -96 (beta doesn't move: 0.010 -> 0.011) | — |

### Reading (robustness)
State trends leave all three null. The placebos are the warning: in the same spec, pet-care employment "predicts" wind + solar (+1.29, p 0.006) and distillery employment "predicts" ET (p < 0.001). So the spec can return significant associations for variables that trend with renewables, and an AI positive would have needed to beat these. DML on first differences agrees with OLS across all four learners: every theta is within about 0.1 log points of zero for P1, and the P2 CI is tight (-0.013 to +0.026). P3 leans positive (+0.08 to +0.10, the gas direction the prediction allowed) but never near significance. Oster adds little. For P1 the coefficient shrinks toward zero as controls enter (delta 0.44, so selection on unobservables half as strong as on observables would erase it), and the bias-adjusted value is about zero. For P2 the coefficient doesn't move, so delta is not meaningful; the estimate is stable and near zero. Caveats: about 336 first-difference observations, and neither DML nor Oster fixes unmeasured confounders or reverse timing.

## Part H: Georgia (`tables/h_georgia_implied_vs_actual.csv`, `h_georgia_profile.csv`)
| | Implied by P1/P2 (95% CI), log points | Actual change 2018-2024 |
|---|---|---|
| ln wind + solar generation | +0.0004 (-0.008, +0.009) | +1.53 |
| ln ET | +0.0004 (-0.002, +0.003) | +0.09 |

Georgia's rank among 51 areas: postings 11th (2018) and 9th (2025); commercial sales 8th and 7th; EPRI 2023 data-center share 14th of 44 (4.26%); A7 36th (2018) and 20th of 47 (2025). (A5 is 0 for every state before 2023, so its 2018 rank is not meaningful.)

**Reading:** Georgia's power index barely moved (+0.04 index units, 2017-2023), so the models attribute essentially none of Georgia's solar build-out (+1.53 log points) or ET growth to AI. Even the far end of the CI is under 0.01 log points. Not a forecast.

## Predictions vs results
- **P1 and P2 near zero:** yes. The "slightly positive at lags 2-3" part: no.
- **P3 null or small positive:** null. It leans positive in DML (+0.08) but is not significant.
- **Batteries complement solar:** the sign agrees, with no significance.
- **Postings weak, commercial load strong against EPRI:** only partly (0.51 vs 0.60), and the pre-registered power index A7 is the weakest of all (0.16).

## Is there a real link?
**(a) Does any AI measure link to renewables once year effects and delays are handled?** No. None of P1-P3 is close (all q = 0.92), in any control version, with either the power index or postings. No distributed-lag sum survives BH, and the two exploratory rows that pass BH fail the lead rule. On 2018-2024, Fang's own specification turns *negative* for postings, and the lead is as large as the lag. The CIs rule out an ET effect above about +0.07 log points per index unit, but not a moderate effect on wind + solar generation.

**(b) Does AI link to gas or coal instead?** Not detectably. Gas generation is null in every version (+0.016 with all controls; +0.08 in DML, p 0.37). Coal retirements are smaller where the power index grew (-107 MW per index unit, p 0.084, not in a family), and delayed retirements are too rare to test (21 events).

**(c) Which "why no effect" story do the data support best?** Measurement, and a TWFE specification that does not recover a known delayed effect. The measures that scale with data-center size (DC jobs, commercial sales) don't vary enough within states. The pre-registered power index ended up measuring commercial load intensity rather than data centers. Tax breaks move DC jobs only weakly. In the RPS positive control, our TWFE specification does not recover the known delayed wind effect on 2020-2025. Saturation and tool-vs-power are where-and-when patterns that fail the lead rule. Out-of-state buying (divisions) and batteries show nothing.

**(d) What did DML and Oster add?** Confirmation, not new information. DML with four learners on first differences gives the same nulls as OLS, with tighter CIs for ET. Oster shows the P1 estimate moving toward zero as controls enter and P2 not moving at all. Neither can address reverse timing, which the lead checks show is the main problem with the earlier positive estimates.

---

# 11b (follow-up, run 2026-11-26)

Prompt `prompts/11b_followup.md`; deviations X10-X16 in `EXPERIMENTS.md` §15.10, logged before any 11b model ran. **Every 11b row is post hoc** (decided after seeing the 11-25 results). Output: `results/2026-11-26/fang_focus/` (`tables/ff11b_results.csv`, figures, `map_data.csv`, `national_trends.csv`). The 11-25 rows above are unchanged.

**Control sets (X11, X14).** D4 is dropped (the Henry Hub x 2015 gas-share term was already in the 09d drivers). `dc_incentive` replaces D6, with the 16 low-confidence states missing.

| Set | Contents | Areas | N (P1, A5) |
|---|---|---|---|
| ALL-11b (main, as asked) | Fang + 09d drivers + weather + dc_incentive + retail choice x trend | 32 | 221 |
| ALL-11b-noD6 | same, without dc_incentive | 48 | 331 |
| ALL-11b-noD3D6 | without weather and dc_incentive | 50 | 344 |

**Reading:** dropping D4 doesn't give "every state". NOAA has no Alaska or Hawaii and the 09d drivers have no DC, so the floor is 48 areas. Making the low-confidence tax-break states missing then removes 16 more. The 48- and 50-area versions are shown next to the main one so the sample effect is visible.

## 1. A5 in place of A7 ("post-hoc fix"; family "primary-A5", 3 tests; `figures/x10_primary_A5.png`)
| Test | ALL-11b | 95% CI | q | ALL-11b-noD6 | Fang controls | Lead rule (lag / lead) |
|---|---|---|---|---|---|---|
| P1 wind + solar | +0.0096 (p 0.44) | -0.015, +0.035 | 0.54 | -0.0045 (0.75) | -0.010 (0.62) | +0.010 / +0.022 |
| P2 ET | +0.0024 (p 0.54) | -0.005, +0.010 | 0.54 | +0.0024 (0.43) | +0.0037 (0.19) | +0.002 / +0.002 |
| P3 gas | -0.0058 (p 0.35) | -0.018, +0.007 | 0.54 | +0.0028 (0.73) | +0.0048 (0.60) | -0.006 / -0.009 |

Units are log points per percentage point of EPRI's 2023 data-center share. A5 at t-1 is nonzero only in 2024 (44 areas; `tables/x10_A5_lag_coverage.csv`), plus 2025 in the no-price, no-EDU version (P1 +0.002, p 0.93, N 388).

**Reading:** the EPRI share, the measure that does track data-center power, shows no link either. Every estimate is near zero and every lead is as large as the lag. The design is weak: one post year compared across states. For Virginia (25.6% share), the upper end of the P1 CI would allow about +0.9 log points, so the null is not tight for the biggest data-center state. Postings (A1) under the same controls: P2 -0.090 (p 0.012), but its lead is -0.111 (p 0.006), so it fails the lead rule. That is the same timing pattern as Part A.

## 2. A7 under the new control sets
| Test | ALL-11b (32 areas) | ALL-11b-noD6 (48) | ALL-11b-noD3D6 (50) | 11-25 all controls (33) |
|---|---|---|---|---|
| P1 | +0.49 (p 0.13) | +0.06 (0.66) | +0.10 (0.46) | +0.012 (0.92) |
| P2 | +0.082 (0.24) | +0.033 (0.29) | +0.042 (0.14) | +0.011 (0.70) |
| P3 | -0.069 (0.47) | +0.082 (0.26) | +0.093 (0.22) | +0.016 (0.74) |

**Reading:** still null everywhere. The 32-area P1 estimate (+0.49) differs a lot from the 33-area one of 11-25 (+0.012) because the two samples contain different states. Like the 11-25 leave-one-out, this says P1 with A7 is driven by a few states, not by a stable relationship.

## 3. Leave-one-state-out (A5 and A1; `figures/x12_loo_dotplot.png`, `x12_loo_dotplot_all11b.png`, `tables/x12_leave_one_state_out.csv`)
| Spec | Test | Full estimate (SE) | Range with one state dropped | States moving it > 1 SE |
|---|---|---|---|---|
| A5, ALL-11b-noD6 | P1 | -0.0045 (0.014) | -0.033 to -0.000 | VA |
| A5, ALL-11b-noD6 | P2 | +0.0024 (0.003) | +0.002 to +0.006 | VA |
| A5, ALL-11b-noD6 | P3 | +0.0028 (0.008) | -0.004 to +0.007 | none |
| A1, ALL-11b-noD6 | P1 / P2 / P3 | +0.134 / -0.046 / +0.116 | +0.066-0.174 / -0.059 to -0.032 / +0.052-0.160 | none |
| A5, ALL-11b | P1 / P2 / P3 | +0.010 / +0.002 / -0.006 | | VA / VA / VA, ME |

**Reading:** Virginia is the only state that moves the A5 estimates by more than one standard error. Without it, P1 turns more negative (-0.033) and P2 slightly more positive (+0.006), and neither becomes significant. That fits A5 being identified mostly by Virginia's very large share. No single state drives the postings estimates. `map_data.csv` carries the P1 (A5, 48-area) drop-one value per state.

## 4. RPS positive control, 2005-2025 (family "poscontrol-2005", 2 tests; `figures/x13_rps_lags.png`, `tables/x13_rps_lags_2005_2025.csv`)
LBNL targets are rebuilt for 2000-2025; they match the existing file exactly for 2015-2025. 29 states have a target > 0 by 2025 (11 in 2005).

| Outcome | Sum of lags 0-5 | q | Sum of lags 3-5 (delayed part) | Lag 0 | N (areas) |
|---|---|---|---|---|---|
| ln wind generation | -0.013 (p 0.29) | 0.29 | **-0.022 (p 0.025)** | +0.004 (0.53) | 799 (44) |
| ln wind + solar | -0.022 (p 0.11) | 0.23 | **-0.042 (p 0.004)** | +0.015 (0.048) | 922 (51) |
| ln solar (comparison) | -0.065 (p 0.004) | — | -0.050 (p 0.019) | -0.018 (0.15) | 650 (50) |

**Reading, plainly: no.** With twenty years of targets, this panel does not recover a positive delayed wind effect. The delayed part (lags 3-5) is negative for wind and for wind + solar, and only the same-year wind + solar term is positive. Two possible reasons, neither tested here. First, LBNL's current schedule restates past targets, which adds error (receipt `lbnl_rps.md`). Second, a target *level* with state and year effects is not the same comparison Deschenes, Malloy & McDonald make. Either way, the lesson for the AI tests stands: our TWFE specification does not recover the known delayed wind effect, so it can't rule out slow AI effects either.

## 5. Tax-break file and the rows that use D6 (X14)
`data/hand_coded/dc_incentives_coded.csv` (moved; log `logs/2026-11-26/phase2_moves.csv`). Rebuilding `data/ff_panel.csv` after the move gives a byte-identical file.

| Row (ALL-11b) | P1 wind + solar | P2 ET | P3 gas |
|---|---|---|---|
| G1 A7 + state trends | -0.040 (0.75) | +0.015 (0.57) | -0.121 (0.40) |
| G1 A5 + state trends | -0.009 (0.12) | -0.001 (0.49) | +0.002 (0.50) |
| G2 pet-care placebo | **+2.57 (<0.001)** | +0.42 (0.069) | +0.31 (0.17) |
| G2 distillery placebo (26 areas) | -0.03 (0.88) | **+0.15 (0.027)** | -0.04 (0.59) |
| G3 FD-OLS (A7) | +0.074 (0.55) | +0.041 (0.25) | -0.050 (0.55) |
| G3 DML lasso / RF / boosting / ensemble | +0.15 / +0.16 / +0.13 / +0.18 (all p > 0.16) | **+0.050 (0.009) / +0.070 (0.028)** / +0.053 (0.11) / **+0.063 (0.027)** | -0.04 to -0.11 (all p > 0.20) |
| G4 Oster delta (A7 / A5) | -4.0 / -6.0 | 9.1 / 2.3 | — |

N = 224 for A7 and 221 for A5 (32 areas); DML N = 224 first differences (32 states). Georgia (`tables/h_georgia_11b.csv`): implied change at most +0.04 (A7) or +0.15 (A5) log points against an actual +1.53. F7 with dc_incentive (12 adopters, 35 areas): data-center jobs rise after a tax break (+0.15 by year 3, p 0.08; post joint F 2.87, p 0.037), and the pre-trend is flat (pre F 0.28, p 0.76). Commercial sales have a borderline pre-trend (p 0.07).

**Reading:**
- **DML, P2:** the one new signal. On the 32-state sample, three of four DML learners find a small positive link between the power index and renewable energy use (+0.05 to +0.07 log points per index point). First-difference OLS on the same data is +0.04 and not significant, and the OLS lag/lead are +0.084 / +0.045 (both n.s.). It is post hoc, on a reduced sample, and not in a pre-registered family, so it is a lead to follow up, not a finding.
- **Placebos:** still the warning. Pet-care jobs "predict" wind + solar even more strongly in this sample, so shared trends remain the main threat.
- **Tax-break first stage:** with the uncertain states removed, tax breaks are followed by more data-center jobs with no pre-trend, which is a cleaner first stage than on 11-25. It is still weak (joint p 0.037), and not used as an IV.

## 6. Exports for the PDF (`map_data.csv`, `national_trends.csv`, `EXPORTS_README.md`)
- **map_data.csv:** 51 rows. ISO by the X15 rule: none 12, MISO 9, PJM 9, SERC-other 8, ISO-NE 6, SPP 4, CAISO 1, NYISO 1, ERCOT 1.
- **national_trends.csv:** 2015-2025.

| | 2018 | 2025 | Change |
|---|---|---|---|
| AI postings | 189,030 | 994,372 | x5.3 (edition break: 795,624 in 2022, then 461,225 in 2023) |
| Data-center jobs | 333,499 | 483,805 (2024; 2025 blank, 4 states suppressed) | +45% |
| Commercial sales (TWh) | 1,382 | 1,503 | +9% |
| Wind + solar (TWh) | 336 | 762 | x2.3 |
| Gas generation (TWh) | 1,472 | 1,811 | +23% |
| Battery MW | 862 | 43,643 | x51 |

**Reading:** nationally, everything rose together after 2018: AI postings, data-center jobs, wind and solar, gas and batteries. That shared rise is part of why Fang's specification finds a positive link and every test with year effects finds none. Fang's positive needs **both** no year effects **and** the 2018-2021 window on June 2023 SEDS: on current SEDS it is -0.019 (p 0.317), and extended to 2018-2024 it is -0.025 (p 0.048). The postings series has a visible edition break (2022 to 2023), which year effects absorb only if it hit all states proportionally.

## Is there a real link? (after 11b)
**Still no.** The measure that tracks data-center power (A5, EPRI) is null in every version, and Virginia alone moves it. Postings keep failing the lead rule. On the longer RPS check, our TWFE specification does not recover the known delayed wind effect. The only positive signal is post hoc: DML on 32 states for renewable energy use (+0.05 to +0.07, p 0.01-0.03), and OLS doesn't confirm it. It is worth one pre-registered follow-up on a larger sample, not a claim.

---

# Corrections (2026-12-01)

Wording only; no estimate changed.

1. **What Fang's positive needs.** The 11b national-trends reading said Fang's positive comes from leaving out year effects. It needs both no year effects and the 2018-2021 window on June 2023 SEDS (+0.0348, p 0.057, N 204; `tables/step0_checks.csv`). On current SEDS the same spec gives -0.019 (p 0.317, `step0_checks.csv`). Extended to 2018-2024 it gives -0.025 (p 0.048; `ff_A_A0-fang6_A1post_Y1_lnET_CF-withEDU_A1_lnpost` in `tables/ff_results.csv`). Original text: "That shared rise is why Fang's specification, with no year effects, finds a positive link, and why every test with year effects finds none."
2. **RPS positive control.** Four lines said the data or design "can't see" or "is blind to" slow channels. What the evidence shows is narrower: our TWFE specification does not recover the known delayed wind effect. The failure may come from the specification (target levels with state and year effects; restated LBNL targets), not from the data. Reworded in Part F (F5), answer (c), 11b section 4 and the 11b conclusion.

## Corrections (2026-12-02, prompt 12)

Wording only; no estimate in this file changed. The post hoc checks of prompt 12 are in `results/2026-12-02/finalize/` (`12_summary.md`).

1. **SEDS change, stated the same way everywhere.** In October 2023 EIA moved wind, solar, hydro and geothermal in SEDS from fossil-fuel-equivalent heat rates (8,767-9,314 Btu/kWh over 2015-2021, varying by year) to captured energy (3,412 Btu/kWh). Those components shrank about 61-63%; biomass and biofuels did not change. States differ in mix, so each state's growth path changed differently, which is why the change moves a slope in a log model (a uniform rescaling would drop out). The earlier "exchange rate / same wind, different yardstick" analogy is withdrawn.
2. **Fang verdict.** Our AI series matches Fang et al.'s Table A1. Two inputs do not: our ln EPU mean is 5.38 vs 6.09, and the gap varies by state-year; our GDP is chained 2017 dollars vs Fang's 2012 dollars. On the June 2023 SEDS we recover 0.0348 (p 0.057), about two-thirds of Fang's 0.0531; columns 1-2 come within 0.002-0.008. Swapping EPU series or dropping EPU closes none of the 0.0183 gap (-24% to +12%); the 2012-dollar GDP rerun was not run (file not provided).
3. **H3 (earlier stage).** The inverse-distance SDM spillover (-0.161, p 0.035) is not robust across weight matrices and windows, and a clean timing test for it is not available; we do not interpret it. The border-weight lead (-0.0406, p 0.027) is an SLX row on 48 states, 2015-2023; the inverse-distance SLX timing rows have past p 0.760 and future p 0.868.
4. **Mediation (earlier stage).** The AI-tech coupling index is built from AI, so entering it alongside AI in the second stage is collinear by construction, and the c'/b split is not separately identified. Economic density is absorbed by GDP per person, population and state FE by accounting identity. H2 belongs in an appendix line.
5. **Lagged controls.** Putting every control at t-1, or dropping contemporaneous GDP and energy price, changes no reading for P1-P3 (A5, A1), the Fang bridge or H1: no row has q < 0.10 and passes the lead rule.
