# Wooldridge, Introductory Econometrics (CH 9–18): summary and methods for ECON 499R (Dec 2, 2026)

**Source:** uploaded PDF, 357 pages, book pp. 316–672 (book page = PDF page + 315). **Coverage:** I read every chapter's Summary and the section structure, and read in full the passages on measurement error and proxies (Ch 9), DiD and differencing (Ch 13), FE/RE/CRE and clustering (Ch 14), IV and its tests (Ch 15), panel SEM (Ch 16). Chapters 10–12 and 17–18 are summarized from their chapter summaries and headings, not read line by line.

**Project context used:** `econ499r-context-handoff-2026-12-02.md`. Fang-centered design: ln ET on AI, EPU and controls, state FE; our version adds AI at t−1, year FE, clustered SEs. All results are nulls with MDEs, a lead about as large as the lag, significant placebos, and a TWFE spec that fails to recover the RPS effect.

---

## Part 1. Chapter-by-chapter summary

### Ch 9. More on specification and data issues (pp. 316–334)
- **Functional form:** detect misspecification with added quadratics, RESET, and the Davidson–MacKinnon test against a nonnested alternative. No new data needed.
- **Random slopes:** if slopes are mean-independent of the regressors, OLS still estimates the average partial effect; interactions with demeaned regressors give it (p. 317).
- **Proxy variables for an omitted variable:** including a good proxy removes or reduces bias. A lagged dependent variable is the standard proxy.
- **Measurement error in y:** harmless for consistency if the error is independent of the regressors; only inflates variance (pp. 318–320).
- **Measurement error in x (classical, CEV):** OLS is biased toward zero (attenuation). With other regressors the factor is σ²_r* / (σ²_r* + σ²_e), where r* is the part of true x left after partialling out the other controls (eq. 9.36, p. 322). Biases on the *other* coefficients can go either way. CEV is "still a strong assumption" (p. 323); a fix needs IV (Ch 15).
- **Nonrandom samples/missing data:** selection based on regressors is fine; selection correlated with the error biases OLS.
- **Outliers/influential observations:** re-estimate with suspect observations dropped.
- **LAD (median regression):** less sensitive to outliers, a special case of quantile regression. It is *not* a robust estimator of the mean: it needs a symmetric error or independence of u from x (p. 334).

### Ch 10. Basic time series regression (pp. 344–373)
- Assumptions TS.1–TS.6 parallel the cross-section ones, but strict exogeneity is stronger and often fails.
- Finite distributed lag models; the long-run propensity (LRP) is the sum of the lag coefficients.
- Logs, dummies, event studies, index numbers, real vs nominal.
- **Trends and seasonality (§10.5):** if y and x both trend, omitting a trend gives a spurious relationship. Include a trend or detrend. Seasonal dummies deseasonalize.

### Ch 11. Further issues with OLS in time series (pp. 380–403)
- OLS is justified asymptotically under stationarity and weak dependence.
- Highly persistent (unit-root) series are dangerous in levels; first differences are usually weakly dependent.
- Dynamically complete models have serially uncorrelated errors.

### Ch 12. Serial correlation and heteroskedasticity (pp. 412–440)
- Serial correlation leaves OLS unbiased (with strict exogeneity) but makes usual SEs too small.
- Tests: t on lagged residual (AR(1)), F/LM for higher order, Durbin–Watson.
- Fixes: Cochrane–Orcutt/Prais–Winsten FGLS (needs strictly exogenous x), or OLS with Newey–West SEs.
- ARCH for dynamic heteroskedasticity.

### Ch 13. Pooled cross sections and simple panel methods (pp. 448–475)
- Independently pooled cross sections: OLS with period dummies; interact time dummies with key variables.
- **Difference-in-differences:** δ1 on (post × treated) (eq. 13.10–13.11, pp. 457–458). Needs a control group and the assumption that treated and control would have trended alike.
- **Panel:** first differencing removes the unobserved effect a_i (p. 467, eq. 13.25). With T > 2 the differenced errors can be serially correlated, so use fully robust (clustered) SEs.
- Time-constant variables drop out.

### Ch 14. Advanced panel methods (pp. 484–501)
- **Fixed effects (within):** efficient if idiosyncratic errors are serially uncorrelated; no assumption about corr(a_i, x).
- **Random effects:** needs a_i uncorrelated with all x; GLS via quasi-demeaning.
- **Correlated random effects (CRE, §14.3, pp. 497–498):** add each unit's time average of x to RE. β_CRE = β_FE. The coefficient γ on the average gives a simple FE-vs-RE test, and time-constant variables can be included.
- **Clustering (pp. 483, 511):** the general route to fully robust SEs when N is moderately large and T is not too large.
- Matched pairs and cluster samples use the same tools.

### Ch 15. Instrumental variables and 2SLS (pp. 513–543)
- A valid instrument is (1) exogenous and (2) partially correlated with the endogenous x. Uses: omitted variables, measurement error, simultaneity.
- **Weak instruments** give large SEs and inconsistency; poor instruments make 2SLS worse than OLS (pp. 521–523, 543).
- **Tests (pp. 535–537):** a regression-based Hausman test for endogeneity; an overidentification test, possible only with more instruments than endogenous variables. Passing is weak comfort.
- **IV with panels (p. 542):** difference first, then IV. A lagged dependent variable in a differenced model needs two or more lags of y as instruments. IV can fix measurement error using a second, independent measure (Ashenfelter–Krueger).

### Ch 16. Simultaneous equations (pp. 555–575)
- For market-type systems where each equation has a ceteris paribus meaning. OLS is biased.
- **Identification:** an equation is identified if an exogenous variable excluded from it appears with a nonzero coefficient in the other (p. 574).
- Estimate by 2SLS. Panel version: difference, then pooled 2SLS, or time-demean and use 2SLS (pp. 573–574).

### Ch 17. Limited dependent variables and selection (pp. 584–622)
- Logit/probit (binary), Tobit (corner solutions, mass at zero), Poisson (counts; exponential mean, elasticity interpretation, robust SEs for over/underdispersion), censored/truncated regression.
- **Sample selection (§17.5):** exogenous selection is harmless; endogenous selection biases OLS. Heckman's two-step corrects incidental truncation.

### Ch 18. Advanced time series (pp. 633–672)
- Infinite/geometric distributed lags; ADF unit-root tests; spurious regression of one I(1) series on another (t tests over-reject, R² does not vanish); cointegration and error-correction models; forecasting.

---

## Part 2. Where this book can help the project

The book covers the *foundations* (measurement error, FE/FD/CRE, clustering, IV, DiD basics, selection, Poisson, LAD). It does **not** cover staggered-adoption DiD, wild-cluster bootstrap, cross-sectional-dependence SEs (Driscoll–Kraay), or double machine learning. Those need other sources.

Ordered easiest to hardest. Per your preference these are plans, not code edits. Most need new results, so I have changed nothing in the repo.

### 1. Re-read the nulls as an attenuation problem (Ch 9.4; eq. 9.36, p. 322). Difficulty: easy, mostly writing plus one calculation.
- **Why:** the AI proxy is the second-biggest suspect in your handoff. Under CEV, β is pulled toward zero by σ²_r* / (σ²_r* + σ²_e), where r* is what is left of AI *after* state FE, year FE and the controls. Two-way FE strips most of the variation, so the signal share is smallest in exactly your preferred spec. That predicts nulls even if a real effect exists.
- **What:** (a) report the within-variation of each AI proxy after FE (partial R² of AI on FE + controls); (b) state the implied attenuation under a few assumed reliability ratios; (c) say plainly that CEV probably fails here, because the proxies measure different things (talent, commercial load), not a noisy version of data-center power. The book itself flags that non-CEV cases are hard (p. 323).
- **Limit:** this explains why the test is weak; it does not rescue a result. MDE already says the same thing in effect-size units.

### 2. Cumulative (long-run) effect instead of single lags (Ch 10.2 LRP; Ch 18.1 for the geometric case). Difficulty: easy to medium.
- **Why:** the main worry is "slow effects" (renewables take years to connect). Testing each lag separately has little power. The LRP, the sum of AI coefficients at t, t−1, t−2, is a single test of the cumulative effect, and its CI is what to compare with the MDE.
- **What:** estimate AI_t, AI_{t−1}, AI_{t−2} together, and test the sum by rewriting the equation so the sum is one coefficient (the book's reparameterization trick). Report the LRP with a clustered CI.
- **Limit:** your informative AI variation is mostly 2023 onward and data end in 2024, so only 1–2 lags are feasible. Say so.

### 3. Correlated random effects as a bridge and for heterogeneity (Ch 14.3). Difficulty: easy.
- **Why:** FE drops time-constant variables, so you cannot ask whether AI matters more in states with solar resource, high baseline gas share, or an RPS. CRE reproduces the FE estimate of AI and lets you include those variables and interact them with AI (p. 498).
- **What:** RE on ln ET with AI, controls, the state mean of AI and the time-constant moderators. The coefficient on mean AI (γ) tells you whether between-state differences in AI behave differently from within-state changes, a direct link to Fang's no-year-FE result and to our two-way FE.
- **Limit:** moderator interactions are exploratory; put them in a BH family.

### 4. Zeros in the wind and solar outcomes: Poisson/PPML (Ch 17.2–17.3). Difficulty: easy to medium.
- **Why:** Georgia has no wind, and other states have zero wind or utility solar in early years. ln(wind) either drops these state-years or needs ln(1+x). That is a sample-selection and functional-form issue (Ch 9.1, 9.5). Poisson regression with an exponential mean handles zeros and gives elasticity/semi-elasticity interpretations (§17.3). Tobit is the textbook option for a corner at zero but assumes normality.
- **What:** re-run P1 (and wind-only, solar-only) as Poisson with state and year effects and clustered SEs. First check how zeros are handled now in `code/R/11*.R` (I have not looked at the code).
- **Limit:** the book covers Poisson for cross sections; fixed-effects Poisson with panels comes from Wooldridge (2010).

### 5. Outliers and quantile (median) regression (Ch 9.5–9.6). Difficulty: easy to medium.
- **Why:** P1 flips with ND (+0.36) and VA (−0.11). The book's advice is to re-estimate without influential observations (you already do leave-one-state-out). LAD or quantile regression asks a different question: does AI shift the *median* or the *upper tail* of growth, where Virginia sits?
- **What:** quantile regressions at 0.25/0.5/0.75 on the **first-differenced** outcome, which removes the state effect. (The book only mentions quantile regression in passing, p. 334, and points to Wooldridge 2010, Ch 12, so the implementation details come from there.)
- **Limit:** LAD estimates the median, not the mean, and needs symmetry or independence of u (p. 334). A median effect near zero would not contradict a mean driven by a few states.

### 6. Treat the tax-break and large-load events as DiD (Ch 13.2, 13.5). Difficulty: medium.
- **Why:** a binary event with a before/after and a control group has a clear identification story, which the continuous AI proxies lack. Candidates: state data-center tax incentives (`data/hand_coded/dc_incentives_coded.csv`, 16 states low confidence), or a large-load threshold crossing.
- **What:** two-period or multi-period panel DiD (eq. 13.25) with an explicit pre-trend or lead check, matching your lead rule.
- **Limit:** the book treats only simple DiD. Staggered adoption (your own "future work" item) needs Callaway–Sant'Anna, Sun–Abraham or similar, which are not in this book. Treat incentive adoption as non-random too: it is itself a response to siting (see item 8).

### 7. Dynamic specification with a lagged dependent variable and IV for it (Ch 9.2, Ch 15 p. 542). Difficulty: medium to hard.
- **Why:** ln ET is highly persistent. A lagged y proxies unobserved state trends in "green propensity" differently from FE. With FE it is biased in short T, so the book's fix is to difference and instrument Δy_{t−1} with two or more lags of y.
- **What:** add ln ET_{t−1}; check sensitivity of the AI coefficient. Compare with FD plus lag-IV.
- **Limit:** T is 7–11 and the effective sample shrinks; weak lag instruments are likely.

### 8. Frame the lead as simultaneity (Ch 16, §16.6). Difficulty: hard, mostly conceptual.
- **Why:** data centers choose states with cheap, abundant power, and renewable supply responds to demand. That is a two-sided system, and it explains why the lead is as large as the lag.
- **What:** in the Limitations/Discussion write the system explicitly and note the identification requirement: one exogenous variable that moves data-center siting but not renewables directly, and one that moves renewables but not siting (p. 574). Then say no such pair is in hand. Only attempt panel 2SLS (FD plus pooled 2SLS) if a credible exclusion is found.
- **Limit:** your IV first stage was weak (KP F = 2.81). The book says weak or invalid instruments make 2SLS worse than OLS (p. 543), so report the first stage and an endogeneity test (p. 536) but do not lean on it.

### 9. Second measure as an instrument for the first (Ch 15.4, Ashenfelter–Krueger, p. 542). Difficulty: medium, probably not worth it.
- **Idea:** use one AI proxy as an IV for another to remove measurement error.
- **Why probably not:** it needs independent errors on a *shared* true variable. Your proxies correlate 0.60 and 0.51 with outside measures and measure different constructs, so exclusion fails. Fine as a sensitivity row; not as a headline.

### 10. Trend/spurious-regression language for Fang's result (Ch 10.5, 18.3). Difficulty: easy, writing only.
- Fang's spec has no year FE over 2018–2021, when AI postings and renewables both trend upward. The book's trend discussion (§10.5) and spurious-regression discussion (§18.3) give you a citable, textbook reason why omitting year effects can produce a positive slope. Use it alongside the SEDS accounting change, not instead of it.

### Not worth it here
- **Serial-correlation fixes for time series (Ch 12 FGLS, Newey–West):** your panel already clusters by state. Cochrane–Orcutt needs strictly exogenous regressors, which the lead evidence argues against.
- **Unit-root and cointegration tests (Ch 18):** with N = 50 and T = 7–11, panel unit-root tests have little power and the book does not cover panel versions. Only relevant for a Virginia-only time-series case study.
- **Heckman (Ch 17.5):** no clean exclusion variable for why a state is in the 33-state sample.
- **Logit/probit:** no binary outcome in the current design.

### Suggested order for the writeup
1. Items 1, 2, 10 are cheap and mostly strengthen the Limitations section.
2. Items 3, 4, 5 are the best new robustness rows (pre-register in EXPERIMENTS.md before running, per your rules).
3. Items 6–9 are future work unless a credible exclusion or clean event turns up.
