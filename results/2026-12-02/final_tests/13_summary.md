# Prompt 13 final tests: summary (2026-12-02)

Every row is **post hoc (13)**, pre-registered in `EXPERIMENTS.md` §17 (commit `08f0126`; deviations X13-1 to X13-7 in §17.1 and §17.11; X13-5 to X13-7 are prompt 13b rules written after seeing the results). A **finding** is a row with BH q < 0.10 within its family **and** a passing lead rule (|lead| < 0.5·|lag| and lead p ≥ 0.10). Everything is "associated with". MDE = 2.8 × CI width / 3.92 (80% power, 5% two-sided). MDE/λ divides by the F13-H attenuation factor λ(10% noise) of the AI measure (A1 0.251; jobs measures use A2 0.804 or their own variant; A5 0.834; A7 0.854), so a null reads "a test this weak, with this much measurement noise, could miss an effect of size MDE/λ". Binary-treatment designs (fect, synthdid, DDD, staggered DiD) have no λ.

Source files: `f13a_results.csv` … `f13f_results.csv`, `f13h_*.csv`, `f13g_*.csv` (all in this folder). Rows reported beside a test (OLD sample, CF-only, other estimators, the lead-check pair) are in the CSVs with `role` ≠ main.

## Scorecard

| family | tests | FAILED | q < 0.10 | lead rule pass | insufficient support (X13-5) | findings (both, after X13-5) |
|---|---|---|---|---|---|---|
| F13-H2 | 6 | 0 | 0 | 5 | 0 | 0 |
| F13-A | 17 | 0 | 5 | 2 | 4 | 0 |
| F13-A-A2b | 17 | 0 | 3 | 4 | 3 | 1 |
| F13-A-A5 | 17 | 0 | 1 | 5 | 3 | 0 |
| F13-A-A7 | 17 | 0 | 3 | 4 | 3 | 1 |
| F13-A-retest | 5 | 0 | 2 | 1 | 0 | 1 |
| F13-B | 11 | 0 | 1 | 4 | 0 | 0 |
| F13-B-A2b | 11 | 0 | 3 | 2 | 0 | 1 |
| F13-B-A5 | 11 | 0 | 3 | 1 | 0 | 0 |
| F13-B-A7 | 11 | 0 | 5 | 5 | 0 | 1 |
| F13-B-relevance | 4 | 0 | 3 | 0 | 0 | 0 |
| F13-C | 12 | 0 | 3 | 3 | 1 | 1 |
| F13-C-pre | 12 | 0 | 3 | 3 | 4 | 0 |
| F13-D | 4 | 0 | 1 | 0 | 0 | 0 |
| F13-D-postings | 4 | 0 | 0 | 0 | 0 | 0 |
| F13-E | 7 | 0 | 0 | 4 | 0 | 0 |
| F13-E-SA | 7 | 0 | 0 | 4 | 0 | 0 |
| F13-F | 42 | 3 | 0 | 4 | 0 | 0 |
| F13-F-LP | 36 | 0 | 0 | 0 | 0 | 0 |
| F13-G-chow (no lead rule; never a finding) | 20 | 0 | 13 | n/a | n/a | 0 |
| F13-G-event (12 families; no lead rule; never a finding) | 252 | 0 | 35 | n/a | n/a | 0 |

## Findings (rewritten in prompt 13b; post hoc rules X13-5 to X13-7)

**Count.** Under the registered rule (BH q < 0.10 within the family and the lead rule) prompt 13 had 8 findings. X13-5 marks 18 PPML main rows as insufficient support (fewer than 10 states or 30 nonzero observations, or no convergence); this removes 2 findings (F13-A-A2b geothermal-gen; F13-A-A5 geothermal-mwadded), leaving **6**: F13-A-A2b solar-gen; F13-A-A7 wind-gen; F13-A-retest R2-A2a; F13-B-A2b totgen; F13-B-A7 gasgen; F13-C new_planned_mw-wind. In the global view (X13-7, one BH over all 194 eligible main rows, display only), 2 pass: F13-A-A2b solar-gen (global q 0.009); F13-A-A7 wind-gen (global q 0.002). Before X13-5 the global view gave 6 of 212 (the audit's 6 of 206 left out the 6 F13-H2 rows; same 6 rows).

- **Primary measure (A1 postings).** One family-level finding, and it is not specific to the AI period: new planned wind MW (EIA-860M, PPML) +1.09 (q 0.085, lead +0.42, p 0.436). The same test on the pre-2022 placebo window is almost as large, +0.99 (p 0.430, N 93), and in one pooled 2019-2024 model the AI(t−1) × post-2021 interaction is -0.227 (p 0.237) (X13-6). Read it as an association present before the AI period, not specific to it. It does not pass the global view. Nothing else on A1 is a finding (F13-A, B, D, E, F, H).
- **A7 is the commercial-load index, not an AI measure** (it failed validation, X7). On it, wind generation is -0.084 (q <0.001) and gas generation -0.090 (q 0.093): a rising commercial-load index is associated with less wind and less gas generation. These are not AI findings.
- **Data-center jobs, NAICS-adjusted (A2b), a secondary measure.** Solar generation +1.11 (q 0.004), total generation +0.111 (q 0.083) and power-sector CO2 +0.117 (q 0.105; not a finding). The solar share does not move (+0.0023, p 0.712), nor does gas generation (+0.014, p 0.848). Read together: states adding data-center jobs are associated with more total generation, solar included, with no shift in the mix. Cautions: the campus-county variant (A2c, 12 states) is -0.276 (p 0.377); the R2-A2b row fails the lead rule (lead +0.393, p 0.061); the retail-price rows (residential +1.04, commercial +1.01) fail the lead rule (leads +0.69, p 0.106; +0.96, p 0.014). The re-test R2-A2a (jobs with 2022 dropped → ln wind + solar, Fang's controls only) is also a family finding, +0.516 (q 0.062, lead +0.238, p 0.181); with only Fang's controls it is the weakest-controlled of the six.
- **Reading.** No AI measure shows an association with the renewable mix that holds across measures, timing and multiple testing. The one primary-measure finding predates the AI period; the data-center-jobs rows describe more generation overall, not a shift toward renewables. Everything is "associated with".

### F13-C planned wind beside its placebo (X13-6)

| row | estimate | 95% CI | p | q | N | states |
|---|---|---|---|---|---|---|
| F13-C new planned wind, 2019-2024 | +1.0855 | [+0.1626, +2.0085] | 0.021 | 0.085 | 210 | 35 |
| F13-C-pre placebo, 2019-2021 | +0.9924 | [-1.4704, +3.4551] | 0.430 | 0.859 | 93 | 31 |
| pooled 2019-2024: AI(t-1), 2019-2021 slope | +0.9009 | [+0.0264, +1.7753] | 0.043 |  | 210 | 35 |
| pooled 2019-2024: AI(t-1) x 1[year >= 2022] | -0.2273 | [-0.6040, +0.1495] | 0.237 |  | 210 | 35 |
| pooled 2019-2024: AI(t-1), 2022-2024 slope (sum) | +0.6736 | [-0.3207, +1.6679] | 0.178 |  | 210 | 35 |

### X13-5 insufficient-support rows (main rows; kept, never findings)

| family | test | AI | estimate | p | states with nonzero outcome | nonzero obs | converged |
|---|---|---|---|---|---|---|---|
| F13-A | biomass-mwadded | A1 | -7.560 | 0.018 | 18 | 29 | yes |
| F13-A | geothermal-gen | A1 | -0.276 | 0.055 | 6 | 36 | yes |
| F13-A | geothermal-mwadded | A1 | -13.904 | <0.001 | 2 | 9 | no |
| F13-A | hydro-mwadded | A1 | +2.571 | 0.596 | 14 | 19 | yes |
| F13-A-A2b | geothermal-gen | A2b | +0.374 | <0.001 | 6 | 42 | yes |
| F13-A-A2b | geothermal-mwadded | A2b | -74.865 | 0.004 | 3 | 12 | no |
| F13-A-A2b | hydro-mwadded | A2b | +4.238 | 0.666 | 14 | 21 | yes |
| F13-A-A5 | geothermal-gen | A5 | -0.005 | 0.454 | 6 | 42 | yes |
| F13-A-A5 | geothermal-mwadded | A5 | +38.831 | <0.001 | 3 | 12 | no |
| F13-A-A5 | hydro-mwadded | A5 | -0.420 | 0.014 | 14 | 21 | yes |
| F13-A-A7 | geothermal-gen | A7 | -0.105 | 0.246 | 6 | 42 | yes |
| F13-A-A7 | geothermal-mwadded | A7 | +108.702 | 0.202 | 3 | 12 | no |
| F13-A-A7 | hydro-mwadded | A7 | -4.675 | 0.499 | 14 | 21 | yes |
| F13-C | new_canceled_mw-battery | A1 | +12.643 | 0.043 | 16 | 29 | no |
| F13-C-pre | new_canceled_mw-battery | A1 | +101.154 | 0.005 | 4 | 7 | no |
| F13-C-pre | new_canceled_mw-gas | A1 | +143.904 | 0.224 | 15 | 23 | no |
| F13-C-pre | new_canceled_mw-solar | A1 | -108.337 | <0.001 | 16 | 29 | no |
| F13-C-pre | new_canceled_mw-wind | A1 | -260.884 | <0.001 | 18 | 27 | no |

### Main rows with |estimate| > 10 (for review)

| family | test | AI | estimate | p | states with nonzero outcome | nonzero obs | insufficient support |
|---|---|---|---|---|---|---|---|
| F13-A | geothermal-mwadded | A1 | -13.90 | <0.001 | 2 | 9 | yes |
| F13-A-A2b | geothermal-mwadded | A2b | -74.86 | 0.004 | 3 | 12 | yes |
| F13-A-A5 | geothermal-mwadded | A5 | +38.83 | <0.001 | 3 | 12 | yes |
| F13-A-A7 | biomass-mwadded | A7 | -14.15 | 0.063 | 20 | 34 | no |
| F13-A-A7 | geothermal-mwadded | A7 | +108.70 | 0.202 | 3 | 12 | yes |
| F13-C | new_canceled_mw-battery | A1 | +12.64 | 0.043 | 16 | 29 | yes |
| F13-C-pre | new_canceled_mw-battery | A1 | +101.15 | 0.005 | 4 | 7 | yes |
| F13-C-pre | new_canceled_mw-gas | A1 | +143.90 | 0.224 | 15 | 23 | yes |
| F13-C-pre | new_canceled_mw-solar | A1 | -108.34 | <0.001 | 16 | 29 | yes |
| F13-C-pre | new_canceled_mw-wind | A1 | -260.88 | <0.001 | 18 | 27 | yes |

## Part 1 checks

- `verify.csv`: 91 of 91 checks match (stop point A).
- F13-H gate (stop point B): rows 22 and 26 (−0.0496, p 0.094, N 306; −0.0259, p 0.664, N 357) and the attenuation shares 0.134 and 0.510 reproduce to 3 decimals; the NAICS-step λ is 0.894 vs the audit's 0.892 (X13-2, not a stop item).

## F13-H attenuation (display)

| AI | N | states | within var | var(r*) | share left after FE + CF | λ(10%) | λ(25%) | λ(50%) | λ NAICS step |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 306 | 51 | 0.4287 | 0.0573 | 0.134 | 0.251 | 0.000 | 0.000 |  |
| A2 | 357 | 51 | 0.0405 | 0.0206 | 0.510 | 0.804 | 0.510 | 0.019 | 0.894 |
| A2a | 306 | 51 | 0.0363 | 0.0200 | 0.552 | 0.819 | 0.547 | 0.094 |  |
| A2b | 357 | 51 | 0.0393 | 0.0161 | 0.410 | 0.756 | 0.390 | 0.000 |  |
| A2c | 79 | 14 | 0.0228 | 0.0090 | 0.397 | 0.748 | 0.370 | 0.000 |  |
| A5 | 350 | 51 | 4.4726 | 2.6973 | 0.603 | 0.834 | 0.585 | 0.171 |  |
| A7 | 357 | 51 | 0.0898 | 0.0616 | 0.686 | 0.854 | 0.636 | 0.271 |  |

## F13-H: quantile regressions on yearly changes (BH over 6)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 tau 0.25 | A1 | d ln(wind+solar gen) | qreg | -0.0867 | [-0.1811, -0.0036] | 0.064 | 0.382 | +0.0128 (0.758) | pass | 255 | 51 | +0.127 | +0.504 | no | ok |
| A1 tau 0.5 | A1 | d ln(wind+solar gen) | qreg | -0.0720 | [-0.1840, +0.0387] | 0.218 | 0.528 | +0.0012 (0.984) | pass | 255 | 51 | +0.159 | +0.633 | no | ok |
| A1 tau 0.75 | A1 | d ln(wind+solar gen) | qreg | -0.0620 | [-0.1754, +0.0907] | 0.352 | 0.528 | +0.0108 (0.914) | pass | 255 | 51 | +0.190 | +0.756 | no | ok |
| A2 tau 0.25 | A2 | d ln(wind+solar gen) | qreg | -0.0256 | [-0.0921, +0.1558] | 0.713 | 0.713 | +0.0074 (0.921) | pass | 355 | 51 | +0.177 | +0.220 | no | ok |
| A2 tau 0.5 | A2 | d ln(wind+solar gen) | qreg | +0.0521 | [-0.0622, +0.3156] | 0.609 | 0.713 | +0.0130 (0.899) | pass | 355 | 51 | +0.270 | +0.336 | no | ok |
| A2 tau 0.75 | A2 | d ln(wind+solar gen) | qreg | +0.1531 | [-0.0746, +0.4480] | 0.301 | 0.528 | +0.2458 (0.179) | fail | 355 | 51 | +0.373 | +0.464 | no | ok |

## F13-A: by fuel, A1 postings (main; BH over 17)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery-cum | A1 | cum_battery_mw | ppml | -0.8436 | [-1.4707, -0.2165] | 0.008 | 0.036 | -1.4633 (<0.001) | fail | 246 | 41 | +0.896 | +3.564 | no | ok |
| battery-mwadded | A1 | add_battery_mw | ppml | -0.3730 | [-1.2413, +0.4954] | 0.400 | 0.523 | -1.6923 (0.046) | fail | 210 | 35 | +1.241 | +4.936 | no | ok |
| biomass-gen | A1 | g_bio | ppml | -0.0019 | [-0.0682, +0.0644] | 0.955 | 0.955 | -0.0369 (0.423) | fail | 282 | 47 | +0.095 | +0.377 | no | ok |
| biomass-mwadded | A1 | add_biomass_mw | ppml | -7.5596 | [-13.8240, -1.2951] | 0.018 | 0.061 | -6.3415 (0.100) | fail | 108 | 18 | +8.949 | +35.606 | no (insufficient support, X13-5) | ok |
| biomass-share | A1 | sh_bio | ols | -0.0088 | [-0.0192, +0.0017] | 0.098 | 0.208 | -0.0067 (0.180) | fail | 288 | 48 | +0.015 | +0.059 | no | ok |
| geothermal-gen | A1 | g_geo | ppml | -0.2764 | [-0.5589, +0.0062] | 0.055 | 0.141 | -0.1911 (<0.001) | fail | 36 | 6 | +0.404 | +1.606 | no (insufficient support, X13-5) | ok |
| geothermal-mwadded | A1 | add_geothermal_mw | ppml | -13.9042 | [-13.9043, -13.9041] | <0.001 | <0.001 | +42.6531 (<0.001) | fail | 12 | 2 | +1.21e-04 | +4.82e-04 | no (insufficient support, X13-5) | ok |
| geothermal-share | A1 | sh_geo | ols | +0.0002 | [-0.0003, +0.0008] | 0.441 | 0.536 | +2.03e-06 (0.987) | pass | 288 | 48 | +7.85e-04 | +0.003 | no | ok |
| hydro-gen | A1 | g_hydro | ppml | -0.0402 | [-0.1249, +0.0444] | 0.352 | 0.498 | +0.0379 (0.344) | fail | 276 | 46 | +0.121 | +0.481 | no | ok |
| hydro-mwadded | A1 | add_hydro_mw | ppml | +2.5711 | [-6.9464, +12.0886] | 0.596 | 0.676 | +3.5696 (0.038) | fail | 84 | 14 | +13.596 | +54.096 | no (insufficient support, X13-5) | ok |
| hydro-share | A1 | sh_hydro | ols | -0.0101 | [-0.0250, +0.0048] | 0.178 | 0.337 | -0.0149 (0.158) | fail | 288 | 48 | +0.021 | +0.085 | no | ok |
| solar-gen | A1 | g_solar | ppml | +0.5663 | [+0.2238, +0.9089] | 0.001 | 0.007 | +0.3725 (0.097) | fail | 282 | 47 | +0.489 | +1.947 | no | ok |
| solar-mwadded | A1 | add_solar_mw | ppml | +1.0253 | [+0.6031, +1.4476] | <0.001 | <0.001 | +1.0580 (0.002) | fail | 282 | 47 | +0.603 | +2.400 | no | ok |
| solar-share | A1 | sh_solar | ols | -0.0044 | [-0.0129, +0.0040] | 0.299 | 0.475 | -0.0050 (0.133) | fail | 288 | 48 | +0.012 | +0.048 | no | ok |
| wind-gen | A1 | g_wind | ppml | -0.0394 | [-0.1151, +0.0362] | 0.307 | 0.475 | +0.0674 (0.119) | fail | 246 | 41 | +0.108 | +0.430 | no | ok |
| wind-mwadded | A1 | add_wind_mw | ppml | +0.7087 | [-0.0237, +1.4411] | 0.058 | 0.141 | -0.3024 (0.443) | pass | 198 | 33 | +1.046 | +4.163 | no | ok |
| wind-share | A1 | sh_wind | ols | -0.0037 | [-0.0206, +0.0132] | 0.660 | 0.701 | +0.0128 (0.260) | fail | 288 | 48 | +0.024 | +0.096 | no | ok |

## F13-A, A2b jobs (secondary measure; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery-cum | A2b | cum_battery_mw | ppml | -1.1191 | [-2.9564, +0.7182] | 0.233 | 0.565 | +1.6226 (0.242) | fail | 287 | 41 | +2.625 | +3.472 | no | ok |
| battery-mwadded | A2b | add_battery_mw | ppml | -1.3808 | [-4.9186, +2.1569] | 0.444 | 0.755 | +6.1528 (0.009) | fail | 252 | 36 | +5.054 | +6.685 | no | ok |
| biomass-gen | A2b | g_bio | ppml | +0.0809 | [-0.2045, +0.3664] | 0.579 | 0.755 | +0.1715 (0.293) | fail | 329 | 47 | +0.408 | +0.539 | no | ok |
| biomass-mwadded | A2b | add_biomass_mw | ppml | -3.6479 | [-8.4011, +1.1054] | 0.133 | 0.376 | -21.8564 (0.003) | fail | 140 | 20 | +6.790 | +8.982 | no | ok |
| biomass-share | A2b | sh_bio | ols | -0.0016 | [-0.0082, +0.0049] | 0.616 | 0.755 | -0.0037 (0.318) | fail | 336 | 48 | +0.009 | +0.012 | no | ok |
| geothermal-gen | A2b | g_geo | ppml | +0.3743 | [+0.2080, +0.5406] | <0.001 | <0.001 | -0.1710 (0.849) | pass | 42 | 6 | +0.238 | +0.314 | no (insufficient support, X13-5) | ok |
| geothermal-mwadded | A2b | add_geothermal_mw | ppml | -74.8648 | [-125.4813, -24.2484] | 0.004 | 0.021 | -227.6417 (<0.001) | fail | 21 | 3 | +72.309 | +95.649 | no (insufficient support, X13-5) | ok |
| geothermal-share | A2b | sh_geo | ols | +0.0003 | [-0.0005, +0.0010] | 0.526 | 0.755 | -0.0005 (0.298) | fail | 336 | 48 | +0.001 | +0.001 | no | ok |
| hydro-gen | A2b | g_hydro | ppml | -0.0250 | [-0.1974, +0.1475] | 0.777 | 0.777 | -0.0195 (0.867) | fail | 322 | 46 | +0.246 | +0.326 | no | ok |
| hydro-mwadded | A2b | add_hydro_mw | ppml | +4.2382 | [-15.0365, +23.5130] | 0.666 | 0.755 | +17.9644 (0.117) | fail | 98 | 14 | +27.535 | +36.423 | no (insufficient support, X13-5) | ok |
| hydro-share | A2b | sh_hydro | ols | -0.0557 | [-0.1276, +0.0162] | 0.126 | 0.376 | -0.0476 (0.212) | fail | 336 | 48 | +0.103 | +0.136 | no | ok |
| solar-gen | A2b | g_solar | ppml | +1.1088 | [+0.4832, +1.7344] | <0.001 | 0.004 | -0.4665 (0.283) | pass | 329 | 47 | +0.894 | +1.182 | **yes** | ok |
| solar-mwadded | A2b | add_solar_mw | ppml | +1.8563 | [+0.0069, +3.7058] | 0.049 | 0.209 | -0.1279 (0.865) | pass | 329 | 47 | +2.642 | +3.495 | no | ok |
| solar-share | A2b | sh_solar | ols | +0.0023 | [-0.0101, +0.0147] | 0.712 | 0.756 | -0.0008 (0.926) | pass | 336 | 48 | +0.018 | +0.023 | no | ok |
| wind-gen | A2b | g_wind | ppml | +0.1864 | [-0.1754, +0.5481] | 0.313 | 0.664 | +0.3018 (0.093) | fail | 287 | 41 | +0.517 | +0.684 | no | ok |
| wind-mwadded | A2b | add_wind_mw | ppml | -0.4134 | [-1.7138, +0.8870] | 0.533 | 0.755 | +0.9802 (0.211) | fail | 231 | 33 | +1.858 | +2.457 | no | ok |
| wind-share | A2b | sh_wind | ols | +0.0196 | [-0.0633, +0.1025] | 0.636 | 0.755 | +0.0184 (0.689) | fail | 336 | 48 | +0.118 | +0.157 | no | ok |

## F13-A, A5 EPRI share (secondary; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery-cum | A5 | cum_battery_mw | ppml | +0.1061 | [-0.0259, +0.2382] | 0.115 | 0.391 | +0.1268 (0.132) | fail | 283 | 41 | +0.189 | +0.226 | no | ok |
| battery-mwadded | A5 | add_battery_mw | ppml | +0.1060 | [-0.0568, +0.2687] | 0.202 | 0.429 | +0.2011 (0.128) | fail | 249 | 36 | +0.233 | +0.279 | no | ok |
| biomass-gen | A5 | g_bio | ppml | +0.0056 | [+0.0007, +0.0106] | 0.025 | 0.144 | +0.0067 (0.011) | fail | 324 | 47 | +0.007 | +0.008 | no | ok |
| biomass-mwadded | A5 | add_biomass_mw | ppml | +0.3537 | [-0.1814, +0.8888] | 0.195 | 0.429 | +0.4988 (0.433) | fail | 139 | 20 | +0.764 | +0.916 | no | ok |
| biomass-share | A5 | sh_bio | ols | +0.0003 | [-0.0003, +0.0008] | 0.330 | 0.555 | +0.0006 (0.160) | fail | 331 | 48 | +7.99e-04 | +9.58e-04 | no | ok |
| geothermal-gen | A5 | g_geo | ppml | -0.0049 | [-0.0177, +0.0079] | 0.454 | 0.555 | -0.0371 (0.617) | fail | 42 | 6 | +0.018 | +0.022 | no (insufficient support, X13-5) | ok |
| geothermal-mwadded | A5 | add_geothermal_mw | ppml | +38.8314 | [+24.7708, +52.8919] | <0.001 | <0.001 | -4.7949 (0.823) | pass | 21 | 3 | +20.087 | +24.079 | no (insufficient support, X13-5) | ok |
| geothermal-share | A5 | sh_geo | ols | -3.72e-05 | [-0.0001, +5.45e-05] | 0.419 | 0.555 | +6.06e-07 (0.973) | pass | 331 | 48 | +1.31e-04 | +1.57e-04 | no | ok |
| hydro-gen | A5 | g_hydro | ppml | -0.0059 | [-0.0148, +0.0030] | 0.193 | 0.429 | -0.0026 (0.599) | pass | 319 | 46 | +0.013 | +0.015 | no | ok |
| hydro-mwadded | A5 | add_hydro_mw | ppml | -0.4202 | [-0.7565, -0.0840] | 0.014 | 0.122 | -0.2852 (0.402) | fail | 98 | 14 | +0.480 | +0.576 | no (insufficient support, X13-5) | ok |
| hydro-share | A5 | sh_hydro | ols | +0.0008 | [-0.0012, +0.0028] | 0.424 | 0.555 | +0.0012 (0.264) | fail | 331 | 48 | +0.003 | +0.003 | no | ok |
| solar-gen | A5 | g_solar | ppml | +0.0035 | [-0.0180, +0.0250] | 0.749 | 0.752 | +0.0265 (0.190) | fail | 318 | 46 | +0.031 | +0.037 | no | ok |
| solar-mwadded | A5 | add_solar_mw | ppml | -0.0104 | [-0.0457, +0.0250] | 0.566 | 0.641 | -0.0242 (0.412) | fail | 318 | 46 | +0.050 | +0.061 | no | ok |
| solar-share | A5 | sh_solar | ols | +0.0001 | [-0.0007, +0.0010] | 0.752 | 0.752 | +0.0003 (0.499) | fail | 331 | 48 | +0.001 | +0.001 | no | ok |
| wind-gen | A5 | g_wind | ppml | -0.0092 | [-0.0186, +0.0002] | 0.055 | 0.234 | -0.0064 (0.299) | fail | 277 | 40 | +0.013 | +0.016 | no | ok |
| wind-mwadded | A5 | add_wind_mw | ppml | +0.0468 | [-0.0766, +0.1702] | 0.457 | 0.555 | +0.0011 (0.966) | pass | 223 | 32 | +0.176 | +0.211 | no | ok |
| wind-share | A5 | sh_wind | ols | -0.0009 | [-0.0031, +0.0014] | 0.442 | 0.555 | -0.0004 (0.804) | pass | 331 | 48 | +0.003 | +0.004 | no | ok |

## F13-A, A7 power index (secondary; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery-cum | A7 | cum_battery_mw | ppml | +1.6174 | [+0.8389, +2.3959] | <0.001 | <0.001 | +1.5047 (<0.001) | fail | 287 | 41 | +1.112 | +1.302 | no | ok |
| battery-mwadded | A7 | add_battery_mw | ppml | +1.4265 | [+0.0435, +2.8094] | 0.043 | 0.184 | +1.8840 (<0.001) | fail | 252 | 36 | +1.976 | +2.313 | no | ok |
| biomass-gen | A7 | g_bio | ppml | +0.1075 | [+0.0484, +0.1665] | <0.001 | 0.002 | +0.0713 (0.025) | fail | 329 | 47 | +0.084 | +0.099 | no | ok |
| biomass-mwadded | A7 | add_biomass_mw | ppml | -14.1493 | [-29.0872, +0.7887] | 0.063 | 0.216 | -2.9173 (0.098) | fail | 140 | 20 | +21.340 | +24.980 | no | ok |
| biomass-share | A7 | sh_bio | ols | +0.0015 | [-0.0010, +0.0039] | 0.238 | 0.386 | +0.0031 (0.042) | fail | 336 | 48 | +0.004 | +0.004 | no | ok |
| geothermal-gen | A7 | g_geo | ppml | -0.1047 | [-0.2814, +0.0720] | 0.246 | 0.386 | +0.1045 (0.138) | fail | 42 | 6 | +0.252 | +0.296 | no (insufficient support, X13-5) | ok |
| geothermal-mwadded | A7 | add_geothermal_mw | ppml | +108.7016 | [-58.3712, +275.7745] | 0.202 | 0.386 | +44.8918 (0.482) | pass | 21 | 3 | +238.676 | +279.389 | no (insufficient support, X13-5) | ok |
| geothermal-share | A7 | sh_geo | ols | -5.53e-05 | [-0.0005, +0.0004] | 0.802 | 0.802 | -8.90e-05 (0.205) | fail | 336 | 48 | +6.30e-04 | +7.37e-04 | no | ok |
| hydro-gen | A7 | g_hydro | ppml | -0.0310 | [-0.0724, +0.0105] | 0.143 | 0.374 | -0.0710 (0.028) | fail | 322 | 46 | +0.059 | +0.069 | no | ok |
| hydro-mwadded | A7 | add_hydro_mw | ppml | -4.6754 | [-18.2295, +8.8787] | 0.499 | 0.606 | +4.2738 (0.006) | fail | 98 | 14 | +19.363 | +22.666 | no (insufficient support, X13-5) | ok |
| hydro-share | A7 | sh_hydro | ols | +0.0038 | [-0.0090, +0.0165] | 0.557 | 0.631 | -0.0006 (0.928) | pass | 336 | 48 | +0.018 | +0.021 | no | ok |
| solar-gen | A7 | g_solar | ppml | +0.1822 | [-0.1659, +0.5303] | 0.305 | 0.432 | +0.2856 (0.163) | fail | 329 | 47 | +0.497 | +0.582 | no | ok |
| solar-mwadded | A7 | add_solar_mw | ppml | -0.1720 | [-0.8212, +0.4771] | 0.603 | 0.641 | +0.1836 (0.617) | fail | 329 | 47 | +0.927 | +1.086 | no | ok |
| solar-share | A7 | sh_solar | ols | -0.0021 | [-0.0068, +0.0025] | 0.360 | 0.470 | -0.0010 (0.667) | fail | 336 | 48 | +0.007 | +0.008 | no | ok |
| wind-gen | A7 | g_wind | ppml | -0.0835 | [-0.1250, -0.0420] | <0.001 | <0.001 | -0.0418 (0.110) | pass | 287 | 41 | +0.059 | +0.069 | **yes** | ok |
| wind-mwadded | A7 | add_wind_mw | ppml | +0.2968 | [-0.1114, +0.7050] | 0.154 | 0.374 | -0.4729 (0.041) | fail | 231 | 33 | +0.583 | +0.683 | no | ok |
| wind-share | A7 | sh_wind | ols | -0.0081 | [-0.0220, +0.0059] | 0.250 | 0.386 | +0.0007 (0.929) | pass | 336 | 48 | +0.020 | +0.023 | no | ok |

## F13-A re-tests (BH over 5)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1a-statetrends | post1000 | ln_gen_wind | ols | -0.0177 | [-0.0413, +0.0058] | 0.135 | 0.226 | +0.0169 (0.197) | fail | 293 | 43 | +0.034 | +0.134 | no | ok |
| R1b-campusjobs | A2c | ln_gen_wind | ols | -0.1603 | [-1.2918, +0.9712] | 0.759 | 0.759 | -0.6251 (0.084) | fail | 97 | 11 | +1.616 | +2.161 | no | ok |
| R2-A2a | A2a | Y3_lnWS | ols | +0.5160 | [+0.0675, +0.9646] | 0.025 | 0.062 | +0.2376 (0.181) | pass | 305 | 51 | +0.641 | +0.783 | **yes** | ok |
| R2-A2b | A2b | Y3_lnWS | ols | +0.6561 | [+0.2012, +1.1111] | 0.006 | 0.028 | +0.3931 (0.061) | fail | 356 | 51 | +0.650 | +0.860 | no | ok |
| R2-A2c | A2c | Y3_lnWS | ols | -0.2755 | [-0.9350, +0.3839] | 0.377 | 0.472 | +0.3229 (0.249) | fail | 77 | 12 | +0.942 | +1.260 | no | ok |

## F13-B: energy as a whole, A1 (BH over 11)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| co2 | A1 | ln_co2_power | ols | +0.1024 | [+0.0387, +0.1660] | 0.002 | 0.024 | +0.0921 (0.014) | fail | 288 | 48 | +0.091 | +0.362 | no | ok |
| coal-share | A1 | share_coal | ols | +0.0147 | [-0.0048, +0.0342] | 0.137 | 0.491 | +0.0189 (0.098) | fail | 288 | 48 | +0.028 | +0.111 | no | ok |
| comsales-pc | A1 | ln_sales_com_pc | ols | +0.0123 | [-0.0333, +0.0580] | 0.589 | 0.720 | +0.0266 (0.232) | fail | 288 | 48 | +0.065 | +0.259 | no | ok |
| gas-share | A1 | share_gas | ols | +0.0055 | [-0.0267, +0.0377] | 0.734 | 0.807 | -0.0073 (0.695) | fail | 288 | 48 | +0.046 | +0.183 | no | ok |
| gasgen | A1 | gen_gas_mwh_e | ppml | +0.0214 | [-0.0507, +0.0936] | 0.561 | 0.720 | -0.0882 (0.140) | fail | 288 | 48 | +0.103 | +0.410 | no | ok |
| netimports | A1 | net_imports | ols | -0.0359 | [-0.1030, +0.0312] | 0.287 | 0.632 | -0.0059 (0.855) | pass | 288 | 48 | +0.096 | +0.381 | no | ok |
| price-com | A1 | price_com861_c_kwh | ols | -0.0562 | [-0.5874, +0.4750] | 0.832 | 0.832 | +0.0251 (0.922) | pass | 288 | 48 | +0.759 | +3.019 | no | ok |
| price-ind | A1 | price_ind_c_kwh | ols | -0.2604 | [-0.6440, +0.1233] | 0.179 | 0.491 | -0.0957 (0.551) | pass | 288 | 48 | +0.548 | +2.181 | no | ok |
| price-res | A1 | price_res_c_kwh | ols | -0.1858 | [-0.8280, +0.4563] | 0.563 | 0.720 | +0.0466 (0.882) | pass | 288 | 48 | +0.917 | +3.650 | no | ok |
| totgen | A1 | ln_gen_total | ols | +0.0477 | [+0.0061, +0.0893] | 0.025 | 0.140 | +0.0263 (0.268) | fail | 288 | 48 | +0.059 | +0.236 | no | ok |
| totsales-pc | A1 | ln_sales_pc | ols | +0.0081 | [-0.0155, +0.0317] | 0.494 | 0.720 | +0.0143 (0.169) | fail | 288 | 48 | +0.034 | +0.134 | no | ok |

## F13-B, A2b (secondary; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| co2 | A2b | ln_co2_power | ols | +0.1167 | [+0.0066, +0.2268] | 0.038 | 0.105 | +0.0313 (0.717) | pass | 336 | 48 | +0.157 | +0.208 | no | ok |
| coal-share | A2b | share_coal | ols | +0.0098 | [-0.0335, +0.0532] | 0.650 | 0.795 | -0.0118 (0.679) | fail | 336 | 48 | +0.062 | +0.082 | no | ok |
| comsales-pc | A2b | ln_sales_com_pc | ols | -0.0413 | [-0.1150, +0.0323] | 0.265 | 0.416 | -0.0682 (0.158) | fail | 336 | 48 | +0.105 | +0.139 | no | ok |
| gas-share | A2b | share_gas | ols | +0.0164 | [-0.0227, +0.0556] | 0.403 | 0.555 | +0.0348 (0.079) | fail | 336 | 48 | +0.056 | +0.074 | no | ok |
| gasgen | A2b | gen_gas_mwh_e | ppml | +0.0144 | [-0.1327, +0.1615] | 0.848 | 0.848 | +0.0497 (0.452) | fail | 336 | 48 | +0.210 | +0.278 | no | ok |
| netimports | A2b | net_imports | ols | -0.1042 | [-0.2349, +0.0266] | 0.116 | 0.212 | -0.1120 (0.160) | fail | 336 | 48 | +0.187 | +0.247 | no | ok |
| price-com | A2b | price_com861_c_kwh | ols | +1.0139 | [+0.3315, +1.6964] | 0.004 | 0.024 | +0.9577 (0.014) | fail | 336 | 48 | +0.975 | +1.290 | no | ok |
| price-ind | A2b | price_ind_c_kwh | ols | +0.5326 | [-0.0337, +1.0988] | 0.065 | 0.142 | +0.5363 (0.137) | fail | 336 | 48 | +0.809 | +1.070 | no | ok |
| price-res | A2b | price_res_c_kwh | ols | +1.0386 | [+0.3552, +1.7221] | 0.004 | 0.024 | +0.6890 (0.106) | fail | 336 | 48 | +0.976 | +1.291 | no | ok |
| totgen | A2b | ln_gen_total | ols | +0.1111 | [+0.0164, +0.2058] | 0.023 | 0.083 | +0.0397 (0.524) | pass | 336 | 48 | +0.135 | +0.179 | **yes** | ok |
| totsales-pc | A2b | ln_sales_pc | ols | +0.0079 | [-0.0384, +0.0543] | 0.732 | 0.805 | -0.0286 (0.386) | fail | 336 | 48 | +0.066 | +0.088 | no | ok |

## F13-B, A5 (secondary; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| co2 | A5 | ln_co2_power | ols | -0.0012 | [-0.0101, +0.0077] | 0.788 | 0.788 | -0.0057 (0.090) | fail | 331 | 48 | +0.013 | +0.015 | no | ok |
| coal-share | A5 | share_coal | ols | +0.0009 | [-0.0016, +0.0034] | 0.486 | 0.608 | +0.0004 (0.727) | pass | 331 | 48 | +0.004 | +0.004 | no | ok |
| comsales-pc | A5 | ln_sales_com_pc | ols | +0.0128 | [+0.0046, +0.0210] | 0.003 | 0.016 | +0.0124 (<0.001) | fail | 331 | 48 | +0.012 | +0.014 | no | ok |
| gas-share | A5 | share_gas | ols | -0.0012 | [-0.0038, +0.0014] | 0.364 | 0.608 | -0.0026 (0.051) | fail | 331 | 48 | +0.004 | +0.004 | no | ok |
| gasgen | A5 | gen_gas_mwh_e | ppml | -0.0010 | [-0.0068, +0.0048] | 0.738 | 0.788 | -0.0084 (0.012) | fail | 331 | 48 | +0.008 | +0.010 | no | ok |
| netimports | A5 | net_imports | ols | +0.0101 | [-0.0005, +0.0208] | 0.062 | 0.169 | +0.0098 (0.007) | fail | 331 | 48 | +0.015 | +0.018 | no | ok |
| price-com | A5 | price_com861_c_kwh | ols | -0.0748 | [-0.1153, -0.0343] | <0.001 | 0.006 | -0.0900 (0.003) | fail | 331 | 48 | +0.058 | +0.069 | no | ok |
| price-ind | A5 | price_ind_c_kwh | ols | +0.0097 | [-0.0188, +0.0382] | 0.498 | 0.608 | -0.0130 (0.549) | fail | 331 | 48 | +0.041 | +0.049 | no | ok |
| price-res | A5 | price_res_c_kwh | ols | -0.0184 | [-0.0640, +0.0273] | 0.422 | 0.608 | -0.1064 (0.002) | fail | 331 | 48 | +0.065 | +0.078 | no | ok |
| totgen | A5 | ln_gen_total | ols | -0.0023 | [-0.0079, +0.0033] | 0.410 | 0.608 | -0.0026 (0.247) | fail | 331 | 48 | +0.008 | +0.010 | no | ok |
| totsales-pc | A5 | ln_sales_pc | ols | +0.0047 | [+0.0011, +0.0083] | 0.012 | 0.043 | +0.0051 (<0.001) | fail | 331 | 48 | +0.005 | +0.006 | no | ok |

## F13-B, A7 (secondary; own BH)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| co2 | A7 | ln_co2_power | ols | +0.0198 | [-0.0291, +0.0688] | 0.419 | 0.512 | -0.0015 (0.943) | pass | 336 | 48 | +0.070 | +0.082 | no | ok |
| coal-share | A7 | share_coal | ols | +0.0145 | [-0.0070, +0.0360] | 0.181 | 0.317 | +0.0013 (0.863) | pass | 336 | 48 | +0.031 | +0.036 | no | ok |
| comsales-pc | A7 | ln_sales_com_pc | ols | +0.1417 | [+0.1098, +0.1736] | <0.001 | <0.001 | +0.1167 (<0.001) | fail | 336 | 48 | +0.046 | +0.053 | no | ok |
| gas-share | A7 | share_gas | ols | -0.0141 | [-0.0361, +0.0078] | 0.202 | 0.317 | -0.0082 (0.316) | pass | 336 | 48 | +0.031 | +0.037 | no | ok |
| gasgen | A7 | gen_gas_mwh_e | ppml | -0.0903 | [-0.1775, -0.0031] | 0.042 | 0.093 | -0.0357 (0.331) | pass | 336 | 48 | +0.125 | +0.146 | **yes** | ok |
| netimports | A7 | net_imports | ols | +0.1118 | [+0.0693, +0.1544] | <0.001 | <0.001 | +0.0674 (<0.001) | fail | 336 | 48 | +0.061 | +0.071 | no | ok |
| price-com | A7 | price_com861_c_kwh | ols | -0.7881 | [-1.0698, -0.5065] | <0.001 | <0.001 | -0.7233 (<0.001) | fail | 336 | 48 | +0.402 | +0.471 | no | ok |
| price-ind | A7 | price_ind_c_kwh | ols | +0.0006 | [-0.3400, +0.3412] | 0.997 | 0.997 | -0.2130 (0.093) | fail | 336 | 48 | +0.487 | +0.570 | no | ok |
| price-res | A7 | price_res_c_kwh | ols | -0.1787 | [-0.5609, +0.2036] | 0.352 | 0.484 | -0.4894 (0.021) | fail | 336 | 48 | +0.546 | +0.639 | no | ok |
| totgen | A7 | ln_gen_total | ols | -0.0034 | [-0.0334, +0.0266] | 0.819 | 0.901 | -0.0004 (0.970) | pass | 336 | 48 | +0.043 | +0.050 | no | ok |
| totsales-pc | A7 | ln_sales_pc | ols | +0.0640 | [+0.0443, +0.0836] | <0.001 | <0.001 | +0.0499 (<0.001) | fail | 336 | 48 | +0.028 | +0.033 | no | ok |

## F13-B relevance check (BH over 4)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pooled | jobs1000 | ln_sales_com_pc | ols | -0.0037 | [-0.0286, +0.0211] | 0.764 | 0.764 | -0.0021 (0.860) | fail | 550 | 50 | +0.035 | +0.044 | no | ok |
| slope-GA | jobs1000 | ln_sales_com_pc | ols | +0.0169 | [+0.0054, +0.0283] | 0.005 | 0.006 | +0.0085 (0.023) | fail | 550 | 50 | +0.016 | +0.020 | no | ok |
| slope-TX | jobs1000 | ln_sales_com_pc | ols | +0.0780 | [+0.0251, +0.1309] | 0.005 | 0.006 | +0.0997 (<0.001) | fail | 550 | 50 | +0.076 | +0.094 | no | ok |
| slope-VA | jobs1000 | ln_sales_com_pc | ols | +0.2325 | [+0.2101, +0.2550] | <0.001 | <0.001 | +0.1958 (<0.001) | fail | 550 | 50 | +0.032 | +0.040 | no | ok |

## F13-C: leading indicators, EIA-860M planned and cancelled MW (BH over 12)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| new_canceled_mw-battery | A1 | new_canceled_mw_battery | ppml | +12.6427 | [+0.4243, +24.8611] | 0.043 | 0.128 | +4.9098 (0.324) | pass | 96 | 16 | +17.455 | +69.448 | no (insufficient support, X13-5) | ok |
| new_canceled_mw-gas | A1 | new_canceled_mw_gas | ppml | -0.5722 | [-3.3887, +2.2442] | 0.690 | 0.753 | -7.0288 (<0.001) | fail | 126 | 21 | +4.023 | +16.008 | no | ok |
| new_canceled_mw-solar | A1 | new_canceled_mw_solar | ppml | +0.8845 | [-0.7415, +2.5104] | 0.286 | 0.573 | -0.8934 (0.284) | fail | 210 | 35 | +2.323 | +9.242 | no | ok |
| new_canceled_mw-wind | A1 | new_canceled_mw_wind | ppml | -0.6896 | [-2.9733, +1.5942] | 0.554 | 0.708 | +0.2301 (0.818) | pass | 132 | 22 | +3.263 | +12.981 | no | ok |
| new_planned_mw-battery | A1 | new_planned_mw_battery | ppml | -0.0373 | [-1.1614, +1.0868] | 0.948 | 0.948 | -2.0707 (0.004) | fail | 252 | 42 | +1.606 | +6.389 | no | ok |
| new_planned_mw-gas | A1 | new_planned_mw_gas | ppml | +0.9459 | [-1.0194, +2.9113] | 0.346 | 0.586 | +1.2503 (0.257) | fail | 234 | 39 | +2.808 | +11.171 | no | ok |
| new_planned_mw-solar | A1 | new_planned_mw_solar | ppml | +0.2488 | [-0.3191, +0.8167] | 0.391 | 0.586 | -0.1447 (0.673) | fail | 288 | 48 | +0.811 | +3.228 | no | ok |
| new_planned_mw-wind | A1 | new_planned_mw_wind | ppml | +1.0855 | [+0.1626, +2.0085] | 0.021 | 0.085 | +0.4199 (0.436) | pass | 210 | 35 | +1.319 | +5.246 | **yes** | ok |
| planned_stock_dec-battery | A1 | planned_stock_dec_battery | ppml | -0.3057 | [-1.4171, +0.8057] | 0.590 | 0.708 | -1.4851 (0.013) | fail | 246 | 41 | +1.588 | +6.317 | no | ok |
| planned_stock_dec-gas | A1 | planned_stock_dec_gas | ppml | +1.7238 | [+0.6235, +2.8241] | 0.002 | 0.026 | +1.1325 (0.007) | fail | 246 | 41 | +1.572 | +6.254 | no | ok |
| planned_stock_dec-solar | A1 | planned_stock_dec_solar | ppml | +0.3469 | [-0.0853, +0.7791] | 0.116 | 0.278 | -0.2166 (0.377) | fail | 288 | 48 | +0.617 | +2.457 | no | ok |
| planned_stock_dec-wind | A1 | planned_stock_dec_wind | ppml | +0.5733 | [+0.1009, +1.0456] | 0.017 | 0.085 | +0.6156 (0.017) | fail | 204 | 34 | +0.675 | +2.685 | no | ok |

## F13-C pre-2022 placebo window (BH over 12; never a finding)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| new_canceled_mw-battery | A1 | new_canceled_mw_battery | ppml | +101.1540 | [+29.8298, +172.4782] | 0.005 | 0.022 | -7.2852 (0.896) | pass | 12 | 4 | +101.892 | +405.397 | no (insufficient support, X13-5) | ok |
| new_canceled_mw-gas | A1 | new_canceled_mw_gas | ppml | +143.9036 | [-88.1112, +375.9184] | 0.224 | 0.538 | +86.6781 (<0.001) | fail | 45 | 15 | +331.450 | +1318.741 | no (insufficient support, X13-5) | ok |
| new_canceled_mw-solar | A1 | new_canceled_mw_solar | ppml | -108.3371 | [-111.0055, -105.6687] | <0.001 | <0.001 | -10.2647 (0.863) | pass | 48 | 16 | +3.812 | +15.167 | no (insufficient support, X13-5) | ok |
| new_canceled_mw-wind | A1 | new_canceled_mw_wind | ppml | -260.8839 | [-278.2520, -243.5158] | <0.001 | <0.001 | -160.5771 (<0.001) | fail | 54 | 18 | +24.812 | +98.718 | no (insufficient support, X13-5) | ok |
| new_planned_mw-battery | A1 | new_planned_mw_battery | ppml | +0.6007 | [-3.1000, +4.3015] | 0.750 | 0.923 | -1.9941 (0.285) | fail | 96 | 32 | +5.287 | +21.034 | no | ok |
| new_planned_mw-gas | A1 | new_planned_mw_gas | ppml | -2.7195 | [-6.6078, +1.1688] | 0.170 | 0.511 | -1.5706 (0.592) | fail | 87 | 29 | +5.555 | +22.101 | no | ok |
| new_planned_mw-solar | A1 | new_planned_mw_solar | ppml | -0.4305 | [-1.9493, +1.0882] | 0.578 | 0.868 | +0.0951 (0.876) | pass | 135 | 45 | +2.170 | +8.632 | no | ok |
| new_planned_mw-wind | A1 | new_planned_mw_wind | ppml | +0.9924 | [-1.4704, +3.4551] | 0.430 | 0.859 | -1.1976 (0.281) | fail | 93 | 31 | +3.518 | +13.998 | no | ok |
| planned_stock_dec-battery | A1 | planned_stock_dec_battery | ppml | +0.4935 | [-1.1025, +2.0895] | 0.544 | 0.868 | -0.2876 (0.672) | fail | 84 | 28 | +2.280 | +9.071 | no | ok |
| planned_stock_dec-gas | A1 | planned_stock_dec_gas | ppml | -0.3194 | [-2.4537, +1.8149] | 0.769 | 0.923 | +2.4538 (0.001) | fail | 93 | 31 | +3.049 | +12.131 | no | ok |
| planned_stock_dec-solar | A1 | planned_stock_dec_solar | ppml | +0.0050 | [-0.7278, +0.7378] | 0.989 | 0.989 | +0.2029 (0.473) | fail | 135 | 45 | +1.047 | +4.165 | no | ok |
| planned_stock_dec-wind | A1 | planned_stock_dec_wind | ppml | -0.0859 | [-1.2203, +1.0485] | 0.882 | 0.962 | +0.4287 (0.289) | fail | 93 | 31 | +1.621 | +6.448 | no | ok |

## F13-D: triple difference by fuel, EPRI exposure (BH over 4)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery | epri | mw | ppml | +0.1291 | [-0.1378, +0.3959] | 0.343 | 0.474 | -0.2554 (0.520) | fail | 516 | 35 | +0.381 |  | no | ok |
| pooled | epri | mw | ppml | -0.0563 | [-0.1758, +0.0632] | 0.356 | 0.474 | -0.0591 (0.697) | fail | 1629 | 44 | +0.171 |  | no | ok |
| solar | epri | mw | ppml | -0.0211 | [-0.1364, +0.0941] | 0.719 | 0.719 | +0.0294 (0.809) | fail | 796 | 40 | +0.165 |  | no | ok |
| wind | epri | mw | ppml | -0.2308 | [-0.4183, -0.0433] | 0.016 | 0.063 | -0.2322 (0.404) | fail | 534 | 32 | +0.268 |  | no | ok |

## F13-D check: postings-growth exposure (BH over 4)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| battery | postgrowth | mw | ppml | -0.9539 | [-4.3309, +2.4230] | 0.580 | 0.580 | +2.2867 (0.188) | fail | 546 | 38 | +4.824 |  | no | ok |
| pooled | postgrowth | mw | ppml | -1.9582 | [-4.1918, +0.2755] | 0.086 | 0.172 | +1.5256 (0.266) | fail | 1820 | 51 | +3.191 |  | no | ok |
| solar | postgrowth | mw | ppml | -2.5840 | [-5.0764, -0.0916] | 0.042 | 0.169 | +1.5932 (0.235) | fail | 880 | 45 | +3.561 |  | no | ok |
| wind | postgrowth | mw | ppml | -1.6780 | [-4.7857, +1.4297] | 0.290 | 0.387 | +1.1452 (0.615) | fail | 552 | 35 | +4.440 |  | no | ok |

## F13-E: staggered DiD, Callaway-Sant'Anna (BH over 7)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| add_battery_per1000 | epoch100mw | add_battery_per1000 | cs | +9.6339 | [+0.3156, +18.9522] | 0.043 | 0.150 | -2.0077 (0.443) | pass | 407 | 37 | +13.312 |  | no | ok |
| add_gas_per1000 | epoch100mw | add_gas_per1000 | cs | +8.0681 | [-11.0078, +27.1441] | 0.407 | 0.651 | -1.9421 (0.560) | pass | 407 | 37 | +27.251 |  | no | ok |
| add_solar_per1000 | epoch100mw | add_solar_per1000 | cs | -2.9882 | [-21.7476, +15.7712] | 0.755 | 0.755 | -13.3112 (0.002) | fail | 407 | 37 | +26.799 |  | no | ok |
| add_wind_per1000 | epoch100mw | add_wind_per1000 | cs | -2.3790 | [-10.0891, +5.3310] | 0.545 | 0.651 | +1.0842 (0.830) | pass | 407 | 37 | +11.014 |  | no | ok |
| sh_gas | epoch100mw | sh_gas | cs | -0.0067 | [-0.0293, +0.0159] | 0.558 | 0.651 | -0.0017 (0.888) | pass | 407 | 37 | +0.032 |  | no | ok |
| sh_solar | epoch100mw | sh_solar | cs | +0.0081 | [-0.0071, +0.0233] | 0.298 | 0.651 | -0.0083 (0.102) | fail | 407 | 37 | +0.022 |  | no | ok |
| sh_wind | epoch100mw | sh_wind | cs | -0.0078 | [-0.0148, -0.0008] | 0.029 | 0.150 | -0.0053 (0.308) | fail | 407 | 37 | +0.010 |  | no | ok |

## F13-E Sun-Abraham (BH over 7)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| add_battery_per1000 | epoch100mw | add_battery_per1000 | sunab | +9.6339 | [+0.4901, +18.7777] | 0.039 | 0.138 | -2.0077 (0.353) | pass | 407 | 37 | +13.063 |  | no | ok |
| add_gas_per1000 | epoch100mw | add_gas_per1000 | sunab | +8.0681 | [-10.4794, +26.6156] | 0.384 | 0.597 | -1.9421 (0.561) | pass | 407 | 37 | +26.496 |  | no | ok |
| add_solar_per1000 | epoch100mw | add_solar_per1000 | sunab | -2.9882 | [-19.3837, +13.4072] | 0.714 | 0.714 | -13.3112 (0.005) | fail | 407 | 37 | +23.422 |  | no | ok |
| add_wind_per1000 | epoch100mw | add_wind_per1000 | sunab | -2.3790 | [-9.4495, +4.6915] | 0.499 | 0.597 | +1.0842 (0.821) | pass | 407 | 37 | +10.101 |  | no | ok |
| sh_gas | epoch100mw | sh_gas | sunab | -0.0067 | [-0.0274, +0.0139] | 0.511 | 0.597 | -0.0017 (0.887) | pass | 407 | 37 | +0.029 |  | no | ok |
| sh_solar | epoch100mw | sh_solar | sunab | +0.0081 | [-0.0055, +0.0216] | 0.236 | 0.551 | -0.0083 (0.089) | fail | 407 | 37 | +0.019 |  | no | ok |
| sh_wind | epoch100mw | sh_wind | sunab | -0.0078 | [-0.0149, -0.0008] | 0.030 | 0.138 | -0.0053 (0.287) | fail | 407 | 37 | +0.010 |  | no | ok |

## F13-F: advanced robustness F1-F6 (one BH family)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1-fect_H_ec | jobs1000 | ln_ec | fect-ife | -0.0060 | [-0.0569, +0.0449] | 0.818 | 0.969 | +0.0114 (0.477) | fail | 484 | 44 | +0.073 |  | no | ok |
| F1-fect_H_ee | jobs1000 | ln_ee | fect-ife | -0.0014 | [-0.0402, +0.0374] | 0.945 | 0.969 | -0.0149 (0.368) | fail | 484 | 44 | +0.055 |  | no | ok |
| F1-fect_H_rs | jobs1000 | renew_share | fect-ife | -0.0046 | [-0.0331, +0.0239] | 0.751 | 0.969 | +0.0409 (0.445) | fail | 484 | 44 | +0.041 |  | no | ok |
| F1-fect_P1 | A1 | Y3_lnWS | fect-ife |  |  |  |  |  |  |  |  |  | FAILED: fect cross-validation not possible: treated states have 5 pre-2023 years, CV needs min.T0 + cv.nobs = 8 (fect defaults) |
| F1-fect_P2 | A1 | Y1_lnET | fect-ife |  |  |  |  |  |  |  |  |  | FAILED: fect cross-validation not possible: treated states have 5 pre-2023 years, CV needs min.T0 + cv.nobs = 8 (fect defaults) |
| F1-fect_P3 | A1 | Y5_lnGas | fect-ife |  |  |  |  |  |  |  |  |  | FAILED: fect cross-validation not possible: treated states have 5 pre-2023 years, CV needs min.T0 + cv.nobs = 8 (fect defaults) |
| F2-synthdid-GA_H_ec | jobs1000 | ln_ec | synthdid | +0.0244 | [-0.0041, +0.0530] | 0.093 | 0.358 | +0.0151 (0.215) | fail | 240 | 24 | +0.041 |  | no | ok |
| F2-synthdid-GA_H_ee | jobs1000 | ln_ee | synthdid | -0.0383 | [-0.0841, +0.0075] | 0.101 | 0.358 | -0.0121 (0.645) | pass | 240 | 24 | +0.065 |  | no | ok |
| F2-synthdid-GA_H_rs | jobs1000 | renew_share | synthdid | -0.0113 | [-0.0685, +0.0459] | 0.698 | 0.969 | +0.0072 (0.851) | fail | 240 | 24 | +0.082 |  | no | ok |
| F2-synthdid-GA_P1 | A1 | Y3_lnWS | synthdid | -0.0512 | [-0.7846, +0.6823] | 0.891 | 0.969 | +0.0883 (0.609) | fail | 168 | 24 | +1.048 |  | no | ok |
| F2-synthdid-GA_P2 | A1 | Y1_lnET | synthdid | -0.0196 | [-0.1377, +0.0985] | 0.745 | 0.969 | -0.0552 (0.251) | fail | 175 | 25 | +0.169 |  | no | ok |
| F2-synthdid-GA_P3 | A1 | Y5_lnGas | synthdid | -0.1192 | [-0.5791, +0.3406] | 0.611 | 0.969 | -0.0718 (0.761) | fail | 168 | 24 | +0.657 |  | no | ok |
| F2-synthdid-VA_H_ec | jobs1000 | ln_ec | synthdid | +0.0312 | [+0.0039, +0.0585] | 0.025 | 0.358 | +0.0746 (<0.001) | fail | 240 | 24 | +0.039 |  | no | ok |
| F2-synthdid-VA_H_ee | jobs1000 | ln_ee | synthdid | -0.0236 | [-0.0692, +0.0221] | 0.311 | 0.619 | -0.0517 (0.074) | fail | 240 | 24 | +0.065 |  | no | ok |
| F2-synthdid-VA_H_rs | jobs1000 | renew_share | synthdid | +0.0040 | [-0.0607, +0.0687] | 0.903 | 0.969 | +0.0294 (0.488) | fail | 240 | 24 | +0.092 |  | no | ok |
| F2-synthdid-VA_P1 | A1 | Y3_lnWS | synthdid | -0.0551 | [-0.9258, +0.8156] | 0.901 | 0.969 | +0.7540 (<0.001) | fail | 168 | 24 | +1.244 |  | no | ok |
| F2-synthdid-VA_P2 | A1 | Y1_lnET | synthdid | +0.0041 | [-0.1105, +0.1188] | 0.944 | 0.969 | +0.0455 (0.347) | fail | 175 | 25 | +0.164 |  | no | ok |
| F2-synthdid-VA_P3 | A1 | Y5_lnGas | synthdid | +0.0276 | [-0.3981, +0.4533] | 0.899 | 0.969 | -0.1962 (0.387) | fail | 168 | 24 | +0.608 |  | no | ok |
| F3-ccep_H_ec | jobs1000 | ln_ec | ccep | -0.0027 | [-0.0183, +0.0129] | 0.734 | 0.969 | -0.0042 (0.566) | fail | 550 | 50 | +0.022 | +0.028 | no | ok |
| F3-ccep_H_ee | jobs1000 | ln_ee | ccep | +0.0031 | [-0.0108, +0.0170] | 0.659 | 0.969 | +0.0155 (0.021) | fail | 550 | 50 | +0.020 | +0.025 | no | ok |
| F3-ccep_H_rs | jobs1000 | renew_share | ccep | +0.0015 | [-0.0096, +0.0126] | 0.788 | 0.969 | -0.0060 (0.271) | fail | 550 | 50 | +0.016 | +0.020 | no | ok |
| F3-ccep_P1 | A1 | Y3_lnWS | ccep | -0.2197 | [-0.4643, +0.0249] | 0.077 | 0.358 | +0.0473 (0.685) | pass | 306 | 51 | +0.349 | +1.390 | no | ok |
| F3-ccep_P2 | A1 | Y1_lnET | ccep | -0.0462 | [-0.0981, +0.0057] | 0.080 | 0.358 | -0.0169 (0.390) | pass | 306 | 51 | +0.074 | +0.295 | no | ok |
| F3-ccep_P3 | A1 | Y5_lnGas | ccep | +0.0560 | [-0.0882, +0.2002] | 0.444 | 0.788 | +0.0670 (0.406) | fail | 300 | 50 | +0.206 | +0.820 | no | ok |
| F4-negctrl_H_ec | jobs1000 | ln_ec | ols | -0.0101 | [-0.0231, +0.0030] | 0.126 | 0.389 | -0.0075 (0.308) | fail | 293 | 41 | +0.019 | +0.023 | no | ok |
| F4-negctrl_H_ee | jobs1000 | ln_ee | ols | +0.0093 | [-0.0045, +0.0231] | 0.182 | 0.447 | +0.0066 (0.396) | fail | 293 | 41 | +0.020 | +0.024 | no | ok |
| F4-negctrl_H_rs | jobs1000 | renew_share | ols | -0.0107 | [-0.0297, +0.0082] | 0.259 | 0.593 | -0.0179 (0.059) | fail | 293 | 41 | +0.027 | +0.034 | no | ok |
| F4-negctrl_P1 | A1 | Y3_lnWS | ols | +0.2351 | [-0.0722, +0.5423] | 0.130 | 0.389 | +0.2516 (0.112) | fail | 193 | 38 | +0.439 | +1.746 | no | ok |
| F4-negctrl_P2 | A1 | Y1_lnET | ols | -0.0679 | [-0.1439, +0.0081] | 0.079 | 0.358 | -0.0892 (0.089) | fail | 193 | 38 | +0.109 | +0.432 | no | ok |
| F4-negctrl_P3 | A1 | Y5_lnGas | ols | +0.1249 | [-0.0590, +0.3089] | 0.177 | 0.447 | +0.1380 (0.191) | fail | 193 | 38 | +0.263 | +1.046 | no | ok |
| F5-divyear_H_ec | jobs1000 | ln_ec | ols | -0.0058 | [-0.0169, +0.0052] | 0.295 | 0.619 | -0.0046 (0.447) | fail | 550 | 50 | +0.016 | +0.020 | no | ok |
| F5-divyear_H_ee | jobs1000 | ln_ee | ols | +0.0056 | [-0.0055, +0.0167] | 0.318 | 0.619 | +0.0054 (0.400) | fail | 550 | 50 | +0.016 | +0.020 | no | ok |
| F5-divyear_H_rs | jobs1000 | renew_share | ols | -0.0057 | [-0.0141, +0.0028] | 0.183 | 0.447 | -0.0113 (0.030) | fail | 550 | 50 | +0.012 | +0.015 | no | ok |
| F5-divyear_P1 | A1 | Y3_lnWS | ols | +0.0008 | [-0.1545, +0.1561] | 0.992 | 0.992 | +0.0709 (0.574) | fail | 288 | 48 | +0.222 | +0.883 | no | ok |
| F5-divyear_P2 | A1 | Y1_lnET | ols | -0.0520 | [-0.1131, +0.0090] | 0.093 | 0.358 | -0.0263 (0.423) | fail | 288 | 48 | +0.087 | +0.347 | no | ok |
| F5-divyear_P3 | A1 | Y5_lnGas | ols | +0.1424 | [-0.0166, +0.3014] | 0.078 | 0.358 | +0.1763 (0.052) | fail | 288 | 48 | +0.227 | +0.904 | no | ok |
| F6-rtoyear_H_ec | jobs1000 | ln_ec | ols | -0.0014 | [-0.0132, +0.0104] | 0.810 | 0.969 | +0.0003 (0.969) | pass | 517 | 47 | +0.017 | +0.021 | no | ok |
| F6-rtoyear_H_ee | jobs1000 | ln_ee | ols | +0.0034 | [-0.0085, +0.0153] | 0.565 | 0.958 | +0.0019 (0.789) | fail | 517 | 47 | +0.017 | +0.021 | no | ok |
| F6-rtoyear_H_rs | jobs1000 | renew_share | ols | -0.0120 | [-0.0242, +0.0002] | 0.054 | 0.358 | -0.0163 (0.024) | fail | 517 | 47 | +0.017 | +0.022 | no | ok |
| F6-rtoyear_P1 | A1 | Y3_lnWS | ols | +0.2272 | [-0.0158, +0.4703] | 0.066 | 0.358 | +0.2702 (0.017) | fail | 270 | 45 | +0.347 | +1.381 | no | ok |
| F6-rtoyear_P2 | A1 | Y1_lnET | ols | -0.0233 | [-0.0783, +0.0317] | 0.398 | 0.740 | -0.0192 (0.518) | fail | 270 | 45 | +0.079 | +0.313 | no | ok |
| F6-rtoyear_P3 | A1 | Y5_lnGas | ols | +0.1374 | [-0.0247, +0.2996] | 0.095 | 0.358 | +0.1995 (0.026) | fail | 270 | 45 | +0.232 | +0.922 | no | ok |

## F13-F local projections (own BH; no lead rule, never a finding)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F8-lp-h0_H_ec | jobs1000 | ln_ec | ols | +0.0017 | [-0.0017, +0.0050] | 0.323 | 0.508 |  |  | 496 | 50 | +0.005 | +0.006 | no | ok |
| F8-lp-h0_H_ee | jobs1000 | ln_ee | ols | -0.0065 | [-0.0125, -0.0005] | 0.034 | 0.208 |  |  | 496 | 50 | +0.009 | +0.011 | no | ok |
| F8-lp-h0_H_rs | jobs1000 | renew_share | ols | +0.0022 | [-0.0006, +0.0049] | 0.118 | 0.392 |  |  | 496 | 50 | +0.004 | +0.005 | no | ok |
| F8-lp-h0_P1 | A1 | Y3_lnWS | ols | -0.0870 | [-0.1688, -0.0052] | 0.038 | 0.208 |  |  | 355 | 51 | +0.117 | +0.465 | no | ok |
| F8-lp-h0_P2 | A1 | Y1_lnET | ols | -0.0109 | [-0.0315, +0.0097] | 0.294 | 0.508 |  |  | 357 | 51 | +0.029 | +0.117 | no | ok |
| F8-lp-h0_P3 | A1 | Y5_lnGas | ols | +0.0685 | [+0.0115, +0.1255] | 0.020 | 0.208 |  |  | 350 | 50 | +0.081 | +0.324 | no | ok |
| F8-lp-h1_H_ec | jobs1000 | ln_ec | ols | +0.0025 | [-0.0041, +0.0090] | 0.451 | 0.577 |  |  | 450 | 50 | +0.009 | +0.012 | no | ok |
| F8-lp-h1_H_ee | jobs1000 | ln_ee | ols | -0.0111 | [-0.0204, -0.0018] | 0.020 | 0.208 |  |  | 450 | 50 | +0.013 | +0.017 | no | ok |
| F8-lp-h1_H_rs | jobs1000 | renew_share | ols | +0.0046 | [-0.0020, +0.0112] | 0.170 | 0.471 |  |  | 450 | 50 | +0.009 | +0.012 | no | ok |
| F8-lp-h1_P1 | A1 | Y3_lnWS | ols | -0.0604 | [-0.1821, +0.0614] | 0.324 | 0.508 |  |  | 355 | 51 | +0.174 | +0.692 | no | ok |
| F8-lp-h1_P2 | A1 | Y1_lnET | ols | -0.0202 | [-0.0642, +0.0238] | 0.361 | 0.541 |  |  | 306 | 51 | +0.063 | +0.250 | no | ok |
| F8-lp-h1_P3 | A1 | Y5_lnGas | ols | +0.1166 | [+0.0058, +0.2274] | 0.040 | 0.208 |  |  | 350 | 50 | +0.158 | +0.630 | no | ok |
| F8-lp-h2_H_ec | jobs1000 | ln_ec | ols | +0.0020 | [-0.0061, +0.0100] | 0.627 | 0.705 |  |  | 400 | 50 | +0.011 | +0.014 | no | ok |
| F8-lp-h2_H_ee | jobs1000 | ln_ee | ols | -0.0137 | [-0.0238, -0.0037] | 0.009 | 0.208 |  |  | 400 | 50 | +0.014 | +0.018 | no | ok |
| F8-lp-h2_H_rs | jobs1000 | renew_share | ols | +0.0081 | [-0.0013, +0.0175] | 0.089 | 0.392 |  |  | 400 | 50 | +0.013 | +0.017 | no | ok |
| F8-lp-h2_P1 | A1 | Y3_lnWS | ols | -0.0486 | [-0.2103, +0.1130] | 0.548 | 0.637 |  |  | 304 | 51 | +0.231 | +0.919 | no | ok |
| F8-lp-h2_P2 | A1 | Y1_lnET | ols | +0.0161 | [-0.0620, +0.0942] | 0.681 | 0.743 |  |  | 255 | 51 | +0.112 | +0.444 | no | ok |
| F8-lp-h2_P3 | A1 | Y5_lnGas | ols | +0.0835 | [-0.0432, +0.2101] | 0.191 | 0.483 |  |  | 300 | 50 | +0.181 | +0.720 | no | ok |
| F8-lp-h3_H_ec | jobs1000 | ln_ec | ols | +0.0017 | [-0.0092, +0.0125] | 0.757 | 0.802 |  |  | 350 | 50 | +0.015 | +0.019 | no | ok |
| F8-lp-h3_H_ee | jobs1000 | ln_ee | ols | -0.0111 | [-0.0246, +0.0024] | 0.106 | 0.392 |  |  | 350 | 50 | +0.019 | +0.024 | no | ok |
| F8-lp-h3_H_rs | jobs1000 | renew_share | ols | +0.0116 | [+0.0005, +0.0226] | 0.040 | 0.208 |  |  | 350 | 50 | +0.016 | +0.020 | no | ok |
| F8-lp-h3_P1 | A1 | Y3_lnWS | ols | +0.1021 | [-0.1040, +0.3082] | 0.324 | 0.508 |  |  | 253 | 51 | +0.294 | +1.171 | no | ok |
| F8-lp-h3_P2 | A1 | Y1_lnET | ols | +0.0404 | [-0.0294, +0.1102] | 0.251 | 0.502 |  |  | 204 | 51 | +0.100 | +0.397 | no | ok |
| F8-lp-h3_P3 | A1 | Y5_lnGas | ols | +0.0733 | [-0.0979, +0.2444] | 0.394 | 0.567 |  |  | 250 | 50 | +0.245 | +0.973 | no | ok |
| F8-lp-h4_H_ec | jobs1000 | ln_ec | ols | +0.0049 | [-0.0077, +0.0174] | 0.440 | 0.577 |  |  | 300 | 50 | +0.018 | +0.022 | no | ok |
| F8-lp-h4_H_ee | jobs1000 | ln_ee | ols | -0.0116 | [-0.0264, +0.0031] | 0.120 | 0.392 |  |  | 300 | 50 | +0.021 | +0.026 | no | ok |
| F8-lp-h4_H_rs | jobs1000 | renew_share | ols | +0.0105 | [-0.0058, +0.0269] | 0.201 | 0.483 |  |  | 300 | 50 | +0.023 | +0.029 | no | ok |
| F8-lp-h4_P1 | A1 | Y3_lnWS | ols | +0.1880 | [-0.1145, +0.4906] | 0.218 | 0.490 |  |  | 202 | 51 | +0.432 | +1.719 | no | ok |
| F8-lp-h4_P2 | A1 | Y1_lnET | ols | -0.0444 | [-0.1044, +0.0155] | 0.143 | 0.428 |  |  | 153 | 51 | +0.086 | +0.341 | no | ok |
| F8-lp-h4_P3 | A1 | Y5_lnGas | ols | +0.0200 | [-0.2278, +0.2679] | 0.872 | 0.897 |  |  | 200 | 50 | +0.354 | +1.409 | no | ok |
| F8-lp-h5_H_ec | jobs1000 | ln_ec | ols | +0.0006 | [-0.0112, +0.0123] | 0.922 | 0.922 |  |  | 250 | 50 | +0.017 | +0.021 | no | ok |
| F8-lp-h5_H_ee | jobs1000 | ln_ee | ols | -0.0080 | [-0.0239, +0.0078] | 0.314 | 0.508 |  |  | 250 | 50 | +0.023 | +0.028 | no | ok |
| F8-lp-h5_H_rs | jobs1000 | renew_share | ols | +0.0103 | [-0.0070, +0.0277] | 0.237 | 0.502 |  |  | 250 | 50 | +0.025 | +0.031 | no | ok |
| F8-lp-h5_P1 | A1 | Y3_lnWS | ols | +0.1396 | [-0.2411, +0.5203] | 0.465 | 0.577 |  |  | 150 | 50 | +0.544 | +2.164 | no | ok |
| F8-lp-h5_P2 | A1 | Y1_lnET | ols | -0.0227 | [-0.0892, +0.0439] | 0.497 | 0.596 |  |  | 102 | 51 | +0.095 | +0.378 | no | ok |
| F8-lp-h5_P3 | A1 | Y5_lnGas | ols | -0.1271 | [-0.4448, +0.1907] | 0.425 | 0.577 |  |  | 150 | 50 | +0.454 | +1.806 | no | ok |

### F13-A-retest-gate (gate rows)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-gate-nov7 | post1000 | ln_gen_wind | ols | -0.0477 | [-0.0775, -0.0179] | 0.002 |  |  |  | 293 | 43 | +0.043 | +0.169 | no | ok |
| R2-gate-unadjusted | A2 | Y3_lnWS | ols | +0.4735 | [+0.0512, +0.8958] | 0.029 |  |  |  | 356 | 51 | +0.603 | +0.750 | no | ok |

### F13-B-relevance-A2b (display) (side block)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pooled | A2b | ln_sales_com_pc | ols | -0.0737 | [-0.1583, +0.0109] | 0.086 |  | -0.1279 (0.047) | fail | 357 | 51 | +0.121 | +0.160 | no | ok |
| pooled | A2b | ln_sales_com_pc | ols | -0.0498 | [-0.1175, +0.0178] | 0.146 |  | -0.1279 (0.047) | fail | 353 | 51 | +0.097 | +0.128 | no | ok |
| pooled | A2b | ln_sales_com_pc | ols | -0.1279 | [-0.2541, -0.0016] | 0.047 |  | -0.1279 (0.047) | fail | 353 | 51 | +0.180 | +0.239 | no | ok |

### F13-E-notyet (display) (not-yet-treated check)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| add_battery_per1000 | epoch100mw | add_battery_per1000 | cs | +7.3051 | [-2.1727, +16.7828] | 0.131 |  | -1.6718 (0.454) | pass | 561 | 51 | +13.540 |  | no | ok |
| add_battery_per1000 | epoch100mw | add_battery_per1000 | cs | -1.6718 | [-6.0473, +2.7036] | 0.454 |  | -1.6718 (0.454) | pass | 561 | 51 | +6.251 |  | no | ok |
| add_battery_per1000 | epoch100mw | add_battery_per1000 | cs | +7.3051 | [-2.1727, +16.7828] | 0.131 |  | -1.6718 (0.454) | pass | 561 | 51 | +13.540 |  | no | ok |
| add_gas_per1000 | epoch100mw | add_gas_per1000 | cs | +6.8512 | [-12.8922, +26.5947] | 0.496 |  | -2.2505 (0.495) | pass | 561 | 51 | +28.205 |  | no | ok |
| add_gas_per1000 | epoch100mw | add_gas_per1000 | cs | -2.2505 | [-8.7182, +4.2172] | 0.495 |  | -2.2505 (0.495) | pass | 561 | 51 | +9.240 |  | no | ok |
| add_gas_per1000 | epoch100mw | add_gas_per1000 | cs | +6.8512 | [-12.8922, +26.5947] | 0.496 |  | -2.2505 (0.495) | pass | 561 | 51 | +28.205 |  | no | ok |
| add_solar_per1000 | epoch100mw | add_solar_per1000 | cs | -3.1835 | [-15.2618, +8.8948] | 0.605 |  | -11.5175 (0.010) | fail | 561 | 51 | +17.255 |  | no | ok |
| add_solar_per1000 | epoch100mw | add_solar_per1000 | cs | -11.5175 | [-20.3108, -2.7242] | 0.010 |  | -11.5175 (0.010) | fail | 561 | 51 | +12.562 |  | no | ok |
| add_solar_per1000 | epoch100mw | add_solar_per1000 | cs | -3.1835 | [-15.2618, +8.8948] | 0.605 |  | -11.5175 (0.010) | fail | 561 | 51 | +17.255 |  | no | ok |
| add_wind_per1000 | epoch100mw | add_wind_per1000 | cs | -4.2400 | [-11.3881, +2.9080] | 0.245 |  | +1.0906 (0.812) | pass | 561 | 51 | +10.211 |  | no | ok |
| add_wind_per1000 | epoch100mw | add_wind_per1000 | cs | +1.0906 | [-7.8871, +10.0684] | 0.812 |  | +1.0906 (0.812) | pass | 561 | 51 | +12.825 |  | no | ok |
| add_wind_per1000 | epoch100mw | add_wind_per1000 | cs | -4.2400 | [-11.3881, +2.9080] | 0.245 |  | +1.0906 (0.812) | pass | 561 | 51 | +10.211 |  | no | ok |
| sh_gas | epoch100mw | sh_gas | cs | -0.0065 | [-0.0293, +0.0164] | 0.578 |  | +0.0071 (0.529) | fail | 561 | 51 | +0.033 |  | no | ok |
| sh_gas | epoch100mw | sh_gas | cs | +0.0071 | [-0.0150, +0.0292] | 0.529 |  | +0.0071 (0.529) | fail | 561 | 51 | +0.032 |  | no | ok |
| sh_gas | epoch100mw | sh_gas | cs | -0.0065 | [-0.0293, +0.0164] | 0.578 |  | +0.0071 (0.529) | fail | 561 | 51 | +0.033 |  | no | ok |
| sh_solar | epoch100mw | sh_solar | cs | +0.0078 | [-0.0075, +0.0231] | 0.319 |  | -0.0090 (0.066) | fail | 561 | 51 | +0.022 |  | no | ok |
| sh_solar | epoch100mw | sh_solar | cs | -0.0090 | [-0.0187, +0.0006] | 0.066 |  | -0.0090 (0.066) | fail | 561 | 51 | +0.014 |  | no | ok |
| sh_solar | epoch100mw | sh_solar | cs | +0.0078 | [-0.0075, +0.0231] | 0.319 |  | -0.0090 (0.066) | fail | 561 | 51 | +0.022 |  | no | ok |
| sh_wind | epoch100mw | sh_wind | cs | -0.0076 | [-0.0149, -0.0002] | 0.043 |  | -0.0043 (0.349) | fail | 561 | 51 | +0.010 |  | no | ok |
| sh_wind | epoch100mw | sh_wind | cs | -0.0043 | [-0.0133, +0.0047] | 0.349 |  | -0.0043 (0.349) | fail | 561 | 51 | +0.013 |  | no | ok |
| sh_wind | epoch100mw | sh_wind | cs | -0.0076 | [-0.0149, -0.0002] | 0.043 |  | -0.0043 (0.349) | fail | 561 | 51 | +0.010 |  | no | ok |

### F13-F-ref (base reference rows)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_H_ec | jobs1000 | ln_ec | ols | -0.0016 | [-0.0136, +0.0105] | 0.795 |  |  |  | 550 | 50 | +0.017 | +0.021 | no | ok |
| base_H_ee | jobs1000 | ln_ee | ols | +0.0022 | [-0.0095, +0.0139] | 0.707 |  |  |  | 550 | 50 | +0.017 | +0.021 | no | ok |
| base_H_rs | jobs1000 | renew_share | ols | -0.0101 | [-0.0223, +0.0020] | 0.100 |  |  |  | 550 | 50 | +0.017 | +0.022 | no | ok |
| base_P1 | A1 | Y3_lnWS | ols | +0.1428 | [-0.0566, +0.3423] | 0.156 |  |  |  | 288 | 48 | +0.285 | +1.134 | no | ok |
| base_P2 | A1 | Y1_lnET | ols | -0.0469 | [-0.1044, +0.0106] | 0.107 |  |  |  | 288 | 48 | +0.082 | +0.327 | no | ok |
| base_P3 | A1 | Y5_lnGas | ols | +0.1140 | [-0.0370, +0.2651] | 0.136 |  |  |  | 288 | 48 | +0.216 | +0.859 | no | ok |

### F13-F-brms (display) (Bayesian partial pooling)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F9-brms_H_ec | jobs1000 | ln_ec | brms | +0.0166 | [-0.0070, +0.0434] |  |  |  |  | 550 | 50 | +0.036 | +0.045 | no | ok |
| F9-brms_H_ee | jobs1000 | ln_ee | brms | -0.0075 | [-0.0405, +0.0240] |  |  |  |  | 550 | 50 | +0.046 | +0.057 | no | ok |
| F9-brms_H_rs | jobs1000 | renew_share | brms | -0.0063 | [-0.0379, +0.0248] |  |  |  |  | 550 | 50 | +0.045 | +0.056 | no | ok |
| F9-brms_P1 | A1 | Y3_lnWS | brms | +0.1077 | [-0.1114, +0.3258] |  |  |  |  | 288 | 48 | +0.312 | +1.243 | no | ok |
| F9-brms_P2 | A1 | Y1_lnET | brms | -0.0327 | [-0.0816, +0.0141] |  |  |  |  | 288 | 48 | +0.068 | +0.272 | no | ok |
| F9-brms_P3 | A1 | Y5_lnGas | brms | +0.0776 | [-0.0124, +0.1668] |  |  |  |  | 288 | 48 | +0.128 | +0.509 | no | ok |

### F13-F-inference (display) (wild bootstrap and Conley)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F10-conley1000_H_ec | jobs1000 | ln_ec | ols | -0.0016 | [-0.0173, +0.0142] | 0.845 |  |  |  | 550 | 50 | +0.022 | +0.028 | no | ok |
| F10-conley1000_H_ee | jobs1000 | ln_ee | ols | +0.0022 | [-0.0169, +0.0213] | 0.820 |  |  |  | 550 | 50 | +0.027 | +0.034 | no | ok |
| F10-conley1000_H_rs | jobs1000 | renew_share | ols | -0.0101 | [-0.0269, +0.0066] | 0.235 |  |  |  | 550 | 50 | +0.024 | +0.030 | no | ok |
| F10-conley1000_P1 | A1 | Y3_lnWS | ols | +0.1428 | [-0.0407, +0.3264] | 0.127 |  |  |  | 288 | 48 | +0.262 | +1.043 | no | ok |
| F10-conley1000_P2 | A1 | Y1_lnET | ols | -0.0469 | [-0.1213, +0.0275] | 0.215 |  |  |  | 288 | 48 | +0.106 | +0.423 | no | ok |
| F10-conley1000_P3 | A1 | Y5_lnGas | ols | +0.1140 | [-0.0671, +0.2951] | 0.216 |  |  |  | 288 | 48 | +0.259 | +1.029 | no | ok |
| F10-conley500_H_ec | jobs1000 | ln_ec | ols | -0.0016 | [-0.0141, +0.0110] | 0.807 |  |  |  | 550 | 50 | +0.018 | +0.022 | no | ok |
| F10-conley500_H_ee | jobs1000 | ln_ee | ols | +0.0022 | [-0.0100, +0.0144] | 0.722 |  |  |  | 550 | 50 | +0.017 | +0.022 | no | ok |
| F10-conley500_H_rs | jobs1000 | renew_share | ols | -0.0101 | [-0.0221, +0.0018] | 0.097 |  |  |  | 550 | 50 | +0.017 | +0.021 | no | ok |
| F10-conley500_P1 | A1 | Y3_lnWS | ols | +0.1428 | [-0.0836, +0.3692] | 0.215 |  |  |  | 288 | 48 | +0.323 | +1.287 | no | ok |
| F10-conley500_P2 | A1 | Y1_lnET | ols | -0.0469 | [-0.1114, +0.0176] | 0.153 |  |  |  | 288 | 48 | +0.092 | +0.367 | no | ok |
| F10-conley500_P3 | A1 | Y5_lnGas | ols | +0.1140 | [-0.0207, +0.2487] | 0.097 |  |  |  | 288 | 48 | +0.192 | +0.766 | no | ok |
| F10-wcb_H_ec | jobs1000 | ln_ec | ols | -0.0016 | [-0.0164, +0.0167] | 0.814 |  |  |  | 550 | 50 | +0.024 | +0.029 | no | ok |
| F10-wcb_H_ee | jobs1000 | ln_ee | ols | +0.0022 | [-0.0153, +0.0157] | 0.723 |  |  |  | 550 | 50 | +0.022 | +0.028 | no | ok |
| F10-wcb_H_rs | jobs1000 | renew_share | ols | -0.0101 | [-0.0253, +0.0049] | 0.128 |  |  |  | 550 | 50 | +0.022 | +0.027 | no | ok |
| F10-wcb_P1 | A1 | Y3_lnWS | ols | +0.1428 | [-0.0586, +0.3510] | 0.167 |  |  |  | 288 | 48 | +0.293 | +1.164 | no | ok |
| F10-wcb_P2 | A1 | Y1_lnET | ols | -0.0469 | [-0.1096, +0.0183] | 0.148 |  |  |  | 288 | 48 | +0.091 | +0.363 | no | ok |
| F10-wcb_P3 | A1 | Y5_lnGas | ols | +0.1140 | [-0.0692, +0.2859] | 0.226 |  |  |  | 288 | 48 | +0.254 | +1.009 | no | ok |

### F13-F-negctrl-diff (display) (AI minus negative-control coefficients)

| test | AI | outcome | est. | estimator | estimate | 95% CI | p | q | lead (p) | lead rule | N | states | MDE | MDE/λ | finding | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F4-negctrl_H_ec_minus_lnDist | jobs1000 | ln_ec | ols | -0.0217 | [-0.0472, +0.0038] | 0.093 |  |  |  | 293 | 45 | +0.036 | +0.045 | no | ok |
| F4-negctrl_H_ec_minus_lnPet | jobs1000 | ln_ec | ols | -0.0635 | [-0.1543, +0.0273] | 0.165 |  |  |  | 293 | 45 | +0.130 | +0.161 | no | ok |
| F4-negctrl_H_ee_minus_lnDist | jobs1000 | ln_ee | ols | +0.0205 | [-0.0057, +0.0468] | 0.121 |  |  |  | 293 | 45 | +0.037 | +0.047 | no | ok |
| F4-negctrl_H_ee_minus_lnPet | jobs1000 | ln_ee | ols | +0.0695 | [-0.0228, +0.1618] | 0.136 |  |  |  | 293 | 45 | +0.132 | +0.164 | no | ok |
| F4-negctrl_H_rs_minus_lnDist | jobs1000 | renew_share | ols | -0.0374 | [-0.0765, +0.0017] | 0.061 |  |  |  | 293 | 45 | +0.056 | +0.070 | no | ok |
| F4-negctrl_H_rs_minus_lnPet | jobs1000 | renew_share | ols | -0.1570 | [-0.3183, +0.0043] | 0.056 |  |  |  | 293 | 45 | +0.230 | +0.287 | no | ok |
| F4-negctrl_P1_minus_lnDist | A1 | Y3_lnWS | ols | +0.2392 | [-0.2076, +0.6860] | 0.285 |  |  |  | 193 | 42 | +0.638 | +2.539 | no | ok |
| F4-negctrl_P1_minus_lnPet | A1 | Y3_lnWS | ols | -0.7133 | [-2.0737, +0.6472] | 0.295 |  |  |  | 193 | 42 | +1.943 | +7.733 | no | ok |
| F4-negctrl_P2_minus_lnDist | A1 | Y1_lnET | ols | -0.2071 | [-0.3404, -0.0738] | 0.003 |  |  |  | 193 | 42 | +0.190 | +0.758 | no | ok |
| F4-negctrl_P2_minus_lnPet | A1 | Y1_lnET | ols | -0.3002 | [-0.6159, +0.0154] | 0.062 |  |  |  | 193 | 42 | +0.451 | +1.794 | no | ok |
| F4-negctrl_P3_minus_lnDist | A1 | Y5_lnGas | ols | +0.0523 | [-0.1448, +0.2494] | 0.594 |  |  |  | 193 | 42 | +0.282 | +1.120 | no | ok |
| F4-negctrl_P3_minus_lnPet | A1 | Y5_lnGas | ols | +0.4457 | [-0.1772, +1.0686] | 0.156 |  |  |  | 193 | 42 | +0.890 | +3.541 | no | ok |

## F13-F HonestDiD (display; average post-period effect, relative magnitudes)

| event study | method | M̄ | 95% CI | excludes 0 |
|---|---|---|---|---|
| F13-D epri pooled | original CI | 0.0 | [-0.4589, +0.0639] | no |
| F13-D epri pooled | relative magnitudes, C-LF | 0.5 | [-0.7342, +0.2590] | no |
| F13-D epri pooled | relative magnitudes, C-LF | 1.0 | [-1.0919, +0.6220] | no |
| F13-D epri solar | original CI | 0.0 | [-0.3218, +0.0234] | no |
| F13-D epri solar | relative magnitudes, C-LF | 0.5 | [-0.6189, +0.2909] | no |
| F13-D epri solar | relative magnitudes, C-LF | 1.0 | [-1.0420, +0.7105] | no |
| F13-D epri wind | original CI | 0.0 | [-0.9617, +0.0630] | no |
| F13-D epri wind | relative magnitudes, C-LF | 0.5 | [-1.6589, +0.6751] | no |
| F13-D epri wind | relative magnitudes, C-LF | 1.0 | [-2.4543, +1.4705] | no |
| F13-D epri battery | original CI | 0.0 | [-0.6298, +0.3124] | no |
| F13-D epri battery | relative magnitudes, C-LF | 0.5 | [-2.3338, +1.8430] | no |
| F13-D epri battery | relative magnitudes, C-LF | 1.0 | [-4.3548, +3.8640] | no |
| F13-E CS add_battery_per1000 | original CI | 0.0 | [-2.0195, +24.6290] | no |
| F13-E CS add_battery_per1000 | relative magnitudes, C-LF | 0.5 | [-8.8465, +32.2558] | no |
| F13-E CS add_battery_per1000 | relative magnitudes, C-LF | 1.0 | [-18.9180, +42.5995] | no |
| F13-E CS add_gas_per1000 | original CI | 0.0 | [-6.8477, +20.9437] | no |
| F13-E CS add_gas_per1000 | relative magnitudes, C-LF | 0.5 | [-23.7036, +36.4780] | no |
| F13-E CS add_gas_per1000 | relative magnitudes, C-LF | 1.0 | [-46.4137, +58.3365] | no |
| F13-E CS add_solar_per1000 | original CI | 0.0 | [-26.5548, +8.8916] | no |
| F13-E CS add_solar_per1000 | relative magnitudes, C-LF | 0.5 | [-40.3704, +24.0774] | no |
| F13-E CS add_solar_per1000 | relative magnitudes, C-LF | 1.0 | [-58.1116, +44.3531] | no |
| F13-E CS add_wind_per1000 | original CI | 0.0 | [-12.7217, +5.7313] | no |
| F13-E CS add_wind_per1000 | relative magnitudes, C-LF | 0.5 | [-21.2050, +15.3618] | no |
| F13-E CS add_wind_per1000 | relative magnitudes, C-LF | 1.0 | [-32.1373, +27.8021] | no |
| F13-E CS sh_gas | original CI | 0.0 | [-0.0470, +0.0185] | no |
| F13-E CS sh_gas | relative magnitudes, C-LF | 0.5 | [-0.0867, +0.0492] | no |
| F13-E CS sh_gas | relative magnitudes, C-LF | 1.0 | [-0.1362, +0.1027] | no |
| F13-E CS sh_solar | original CI | 0.0 | [-0.0116, +0.0388] | no |
| F13-E CS sh_solar | relative magnitudes, C-LF | 0.5 | [-0.0348, +0.0611] | no |
| F13-E CS sh_solar | relative magnitudes, C-LF | 1.0 | [-0.0667, +0.0925] | no |
| F13-E CS sh_wind | original CI | 0.0 | [-0.0249, -0.0007] | yes |
| F13-E CS sh_wind | relative magnitudes, C-LF | 0.5 | [-0.0726, +0.0356] | no |
| F13-E CS sh_wind | relative magnitudes, C-LF | 1.0 | [-0.1231, +0.0849] | no |

## F13-G market signals (descriptive; no lead rule; nothing is a finding)

Audit reproduction: 141 of 166 values match (event days 84/84, index changes 42/44 (2 blanks in the audit), loadings 15/38 at 3 decimals; see X13-3).

### Chow test of the semiconductor loading, break at 2022-12-01 (registered form: r_i − r_m on r_semi − r_m; BH over 20)

| sector | loading 2018-11/2022 | loading 12/2022-2026 | change | NW SE | p | q | N days |
|---|---|---|---|---|---|---|---|
| Clean Edge Green Energy | +0.542 | +0.288 | -0.254 | 0.067 | <0.001 | <0.001 | 2178 |
| Technology | +0.372 | +0.325 | -0.047 | 0.019 | 0.014 | 0.025 | 2304 |
| Software and Computer Services | +0.239 | +0.047 | -0.191 | 0.029 | <0.001 | <0.001 | 2304 |
| Computer Services | +0.104 | +0.001 | -0.103 | 0.033 | 0.002 | 0.004 | 2304 |
| Infrastructure REITs | -0.228 | -0.440 | -0.211 | 0.060 | <0.001 | 0.001 | 1615 |
| Electronic and Electrical Equipment | +0.070 | +0.045 | -0.025 | 0.030 | 0.402 | 0.473 | 2304 |
| Electrical Components | +0.072 | +0.273 | +0.201 | 0.051 | <0.001 | <0.001 | 1615 |
| Machinery: Industrial | -0.038 | -0.096 | -0.058 | 0.027 | 0.034 | 0.052 | 2304 |
| Energy | -0.168 | -0.226 | -0.058 | 0.057 | 0.309 | 0.386 | 2304 |
| Oil, Gas and Coal | -0.201 | -0.238 | -0.037 | 0.060 | 0.538 | 0.598 | 2304 |
| Oil Equipment and Services | -0.122 | -0.079 | +0.043 | 0.077 | 0.577 | 0.608 | 2304 |
| Pipelines | -0.245 | -0.176 | +0.069 | 0.058 | 0.236 | 0.315 | 2304 |
| Coal | -0.069 | -0.030 | +0.039 | 0.081 | 0.629 | 0.629 | 2304 |
| Utilities | -0.417 | -0.288 | +0.129 | 0.036 | <0.001 | 0.001 | 2304 |
| Electricity | -0.405 | -0.243 | +0.161 | 0.039 | <0.001 | <0.001 | 2304 |
| Alternative Electricity | +0.269 | -0.120 | -0.389 | 0.082 | <0.001 | <0.001 | 2304 |
| Conventional Electricity | -0.417 | -0.245 | +0.172 | 0.039 | <0.001 | <0.001 | 2304 |
| Gas, Water and Multi-utilities | -0.453 | -0.390 | +0.063 | 0.036 | 0.081 | 0.115 | 2304 |
| Gas Distribution | -0.446 | -0.350 | +0.096 | 0.042 | 0.023 | 0.039 | 2304 |
| PHLX Semiconductor | +0.937 | +0.804 | -0.133 | 0.041 | 0.001 | 0.003 | 2178 |

The audit-reproducing form (r_i on r_m and r_semi − r_m) is in `f13g_chow.csv` as `F13-G-chow-withmarket (display)`.

### Event study: cumulative abnormal return, % (q within event × window, BH over 21 series)

| event | sector | AR [0] (q) | CAR [0,+1] (q) | CAR [−1,+1] (q) |
|---|---|---|---|---|
| 2022-11-30 | Alternative Electricity | -0.40 (0.892) | -3.09 (0.944) | -4.45 (0.996) |
| 2022-11-30 | Clean Edge Green Energy | +0.25 (0.892) | -1.46 (0.944) | -1.89 (0.996) |
| 2022-11-30 | Coal | -1.19 (0.892) | -3.93 (0.944) | -0.10 (0.996) |
| 2022-11-30 | Computer Services | -0.17 (0.892) | +1.85 (0.658) | +1.36 (0.996) |
| 2022-11-30 | Conventional Electricity | +1.00 (0.758) | +0.75 (0.944) | +0.08 (0.996) |
| 2022-11-30 | Electrical Components | -0.71 (0.758) | -1.21 (0.944) | -0.55 (0.996) |
| 2022-11-30 | Electricity | +0.98 (0.758) | +0.68 (0.944) | -0.01 (0.996) |
| 2022-11-30 | Electronic and Electrical Equipment | -0.44 (0.758) | +0.20 (0.944) | -0.14 (0.996) |
| 2022-11-30 | Energy | -1.50 (0.758) | -2.36 (0.944) | -1.37 (0.996) |
| 2022-11-30 | Gas Distribution | +0.40 (0.892) | -2.43 (0.658) | -2.66 (0.996) |
| 2022-11-30 | Gas, Water and Multi-utilities | +0.85 (0.758) | +0.36 (0.944) | -0.41 (0.996) |
| 2022-11-30 | Infrastructure REITs | -0.38 (0.892) | -0.13 (0.948) | +1.29 (0.996) |
| 2022-11-30 | Machinery: Industrial | -0.88 (0.758) | -0.11 (0.948) | +0.17 (0.996) |
| 2022-11-30 | Oil Equipment and Services | -1.08 (0.892) | -1.22 (0.944) | +1.03 (0.996) |
| 2022-11-30 | Oil, Gas and Coal | -1.59 (0.758) | -2.38 (0.944) | -1.26 (0.996) |
| 2022-11-30 | PHLX Semiconductor | +0.99 (0.758) | +0.33 (0.944) | +0.25 (0.996) |
| 2022-11-30 | Pipelines | -0.63 (0.892) | -0.43 (0.944) | +1.45 (0.996) |
| 2022-11-30 | Semiconductors | +1.10 (0.758) | +0.94 (0.944) | +0.77 (0.996) |
| 2022-11-30 | Software and Computer Services | +1.43 (0.623) | +2.03 (0.658) | +1.55 (0.996) |
| 2022-11-30 | Technology | +1.19 (0.623) | +1.52 (0.658) | +0.72 (0.996) |
| 2022-11-30 | Utilities | +0.87 (0.758) | +0.57 (0.944) | -0.08 (0.996) |
| 2023-05-25 | Alternative Electricity | -1.61 (0.620) | -2.72 (0.495) | -2.06 (0.646) |
| 2023-05-25 | Clean Edge Green Energy | -0.74 (0.731) | -0.75 (0.783) | -1.30 (0.646) |
| 2023-05-25 | Coal | -2.61 (0.485) | -5.86 (0.216) | -7.17 (0.271) |
| 2023-05-25 | Computer Services | -2.62 (0.002) | -2.13 (0.148) | -2.05 (0.266) |
| 2023-05-25 | Conventional Electricity | -1.83 (0.187) | -2.77 (0.149) | -2.94 (0.266) |
| 2023-05-25 | Electrical Components | +3.51 (0.004) | +4.82 (0.008) | +4.38 (0.093) |
| 2023-05-25 | Electricity | -1.83 (0.187) | -2.77 (0.149) | -2.92 (0.266) |
| 2023-05-25 | Electronic and Electrical Equipment | +0.11 (0.901) | +0.51 (0.608) | -0.82 (0.478) |
| 2023-05-25 | Energy | -2.57 (0.249) | -4.14 (0.193) | -3.15 (0.389) |
| 2023-05-25 | Gas Distribution | -1.45 (0.249) | -2.01 (0.229) | -2.31 (0.303) |
| 2023-05-25 | Gas, Water and Multi-utilities | -1.63 (0.244) | -2.17 (0.210) | -2.33 (0.303) |
| 2023-05-25 | Infrastructure REITs | -0.62 (0.731) | -1.78 (0.457) | -3.54 (0.271) |
| 2023-05-25 | Machinery: Industrial | -0.07 (0.927) | -0.25 (0.821) | -1.34 (0.389) |
| 2023-05-25 | Oil Equipment and Services | -3.14 (0.271) | -5.37 (0.193) | -4.05 (0.389) |
| 2023-05-25 | Oil, Gas and Coal | -2.62 (0.249) | -4.18 (0.193) | -3.16 (0.389) |
| 2023-05-25 | PHLX Semiconductor | +5.52 (<0.001) | +9.56 (<0.001) | +8.96 (<0.001) |
| 2023-05-25 | Pipelines | -1.93 (0.249) | -3.76 (0.149) | -3.68 (0.268) |
| 2023-05-25 | Semiconductors | +10.00 (<0.001) | +13.03 (<0.001) | +12.81 (<0.001) |
| 2023-05-25 | Software and Computer Services | +1.61 (0.187) | +1.89 (0.193) | +2.35 (0.266) |
| 2023-05-25 | Technology | +2.73 (<0.001) | +3.48 (0.002) | +3.93 (0.006) |
| 2023-05-25 | Utilities | -1.70 (0.187) | -2.55 (0.149) | -2.66 (0.266) |
| 2024-09-20 | Alternative Electricity | +0.69 (0.993) | -0.02 (0.995) | -5.34 (0.999) |
| 2024-09-20 | Clean Edge Green Energy | -1.37 (0.993) | -0.31 (0.944) | -1.63 (0.999) |
| 2024-09-20 | Coal | +0.78 (0.993) | +0.39 (0.944) | +2.65 (0.999) |
| 2024-09-20 | Computer Services | +0.77 (0.993) | +1.71 (0.427) | +0.85 (0.999) |
| 2024-09-20 | Conventional Electricity | +2.94 (0.066) | +3.78 (0.137) | +2.23 (0.999) |
| 2024-09-20 | Electrical Components | +0.06 (0.993) | -0.35 (0.944) | +0.60 (0.999) |
| 2024-09-20 | Electricity | +2.91 (0.066) | +3.73 (0.137) | +2.13 (0.999) |
| 2024-09-20 | Electronic and Electrical Equipment | -0.62 (0.993) | -0.68 (0.944) | -0.16 (0.999) |
| 2024-09-20 | Energy | -0.17 (0.993) | +1.06 (0.944) | +1.44 (0.999) |
| 2024-09-20 | Gas Distribution | +0.10 (0.993) | +0.78 (0.944) | -0.07 (0.999) |
| 2024-09-20 | Gas, Water and Multi-utilities | +0.54 (0.993) | +1.21 (0.944) | +0.06 (0.999) |
| 2024-09-20 | Infrastructure REITs | +0.88 (0.993) | +1.43 (0.944) | -1.21 (0.999) |
| 2024-09-20 | Machinery: Industrial | -0.80 (0.993) | -0.55 (0.944) | +0.56 (0.999) |
| 2024-09-20 | Oil Equipment and Services | -0.17 (0.993) | +0.79 (0.944) | +2.73 (0.999) |
| 2024-09-20 | Oil, Gas and Coal | -0.16 (0.993) | +1.03 (0.944) | +1.54 (0.999) |
| 2024-09-20 | PHLX Semiconductor | -0.81 (0.993) | -0.75 (0.944) | +0.11 (0.999) |
| 2024-09-20 | Pipelines | +0.51 (0.993) | +1.90 (0.564) | +0.86 (0.999) |
| 2024-09-20 | Semiconductors | -0.52 (0.993) | -0.75 (0.944) | -0.61 (0.999) |
| 2024-09-20 | Software and Computer Services | +0.33 (0.993) | -0.22 (0.944) | -0.13 (0.999) |
| 2024-09-20 | Technology | +0.01 (0.993) | -0.51 (0.944) | -0.00 (0.999) |
| 2024-09-20 | Utilities | +2.05 (0.202) | +2.85 (0.223) | +1.59 (0.999) |
| 2025-01-27 | Alternative Electricity | +0.78 (0.854) | -3.50 (0.444) | -0.48 (0.919) |
| 2025-01-27 | Clean Edge Green Energy | -0.39 (0.858) | -3.62 (0.249) | -2.95 (0.438) |
| 2025-01-27 | Coal | -2.73 (0.352) | -5.27 (0.231) | -6.04 (0.283) |
| 2025-01-27 | Computer Services | +0.98 (0.352) | +1.33 (0.326) | +1.46 (0.408) |
| 2025-01-27 | Conventional Electricity | -3.24 (0.004) | -4.91 (0.002) | -3.66 (0.127) |
| 2025-01-27 | Electrical Components | -4.31 (<0.001) | -5.99 (0.001) | -5.46 (0.020) |
| 2025-01-27 | Electricity | -3.20 (0.004) | -4.90 (0.002) | -3.63 (0.127) |
| 2025-01-27 | Electronic and Electrical Equipment | -0.48 (0.661) | -1.56 (0.231) | -1.77 (0.283) |
| 2025-01-27 | Energy | -0.52 (0.718) | -1.81 (0.326) | -2.67 (0.283) |
| 2025-01-27 | Gas Distribution | +0.86 (0.508) | -0.17 (0.894) | +0.20 (0.919) |
| 2025-01-27 | Gas, Water and Multi-utilities | +1.99 (0.065) | +0.74 (0.618) | +1.01 (0.639) |
| 2025-01-27 | Infrastructure REITs | +4.12 (0.010) | +1.36 (0.580) | +0.90 (0.790) |
| 2025-01-27 | Machinery: Industrial | +1.30 (0.179) | -0.37 (0.775) | +0.73 (0.683) |
| 2025-01-27 | Oil Equipment and Services | -0.93 (0.681) | -3.27 (0.232) | -2.89 (0.403) |
| 2025-01-27 | Oil, Gas and Coal | -0.53 (0.718) | -1.78 (0.326) | -2.63 (0.286) |
| 2025-01-27 | PHLX Semiconductor | -6.30 (<0.001) | -7.10 (0.002) | -8.27 (0.004) |
| 2025-01-27 | Pipelines | -5.94 (<0.001) | -5.75 (0.001) | -6.25 (0.004) |
| 2025-01-27 | Semiconductors | -12.36 (<0.001) | -9.23 (0.002) | -10.76 (0.004) |
| 2025-01-27 | Software and Computer Services | +0.03 (0.967) | +1.38 (0.258) | +1.91 (0.283) |
| 2025-01-27 | Technology | -2.76 (<0.001) | -0.84 (0.444) | -1.07 (0.438) |
| 2025-01-27 | Utilities | -1.48 (0.179) | -2.95 (0.049) | -2.05 (0.298) |

Lead-lag of monthly index changes and physical series: `f13g_leadlag.csv` (display). Rolling loadings: `f13g_rolling_loadings.csv`.

