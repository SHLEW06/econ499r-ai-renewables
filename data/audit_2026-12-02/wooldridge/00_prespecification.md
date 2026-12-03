# Audit checks from Wooldridge Ch 9-18: pre-specification
Written 2026-12-02 17:48 UTC, before any of these models ran. Post hoc, exploratory, audit only: these runs are not part of the
project's registered families and change nothing in results/. If kept, they must be registered in EXPERIMENTS.md section 17 and re-run in R.

Data: data/ff_panel.csv (51 areas incl. DC, 2015-2025). AI measures: A1 = ln AI postings (Stanford AI Index), A2 = ln data-center jobs.
Outcomes: Y1 = ln total renewable energy (SEDS), Y3 = ln wind+solar generation. Controls (Fang's, "CF"): ln EPU composite, ln energy price,
ln real GDP, ln population (thousands), ln bachelor's degrees per 1,000. All AI terms lagged one year unless stated. SEs clustered by state.

B0 baseline: feols(Y ~ AI(t-1) + CF | state + year). Must reproduce paper_numbers row 22 (A1 -> Y1: -0.0496, p 0.094, N 306)
   and row 26 (A2 -> Y1: -0.0259, p 0.664, N 357) before anything else is read.
W1 attenuation (Ch 9.4, eq. 9.36): share of AI(t-1) variance left after state FE, year FE and CF; implied attenuation factor
   lambda = 1 - noise/var(r*) for noise = 10%, 25%, 50% of AI's within-state variance; for A2 also the variance of the
   state-specific 2021->2022 jump (NAICS 2022) as a measured noise component.
W2 long-run propensity (Ch 10.2): AI(t), AI(t-1), AI(t-2) together; report the sum with a clustered CI. Y1 and Y3, A1 and A2.
W3 correlated random effects (Ch 14.3): pooled OLS with year FE, CF, and state means of AI(t-1) and of CF. Report beta (vs FE)
   and gamma on mean AI. Moderators in the two-way FE model, one at a time: AI(t-1) x centered Z, Z in {solar capacity factor,
   wind capacity factor, 2015 gas share, EPRI 2023 data-center share, 2018 RPS target}. BH within the moderator family.
W4 Poisson PPML (Ch 17.3): fepois(level ~ AI(t-1) + CF | state + year), levels = wind+solar MWh, wind MWh, solar MWh,
   total renewable BBtu. Zeros kept. Compare with log-OLS on positive values.
W5 quantile regression on first differences (Ch 9.6): dY3 on dAI(t-1) + dCF + year dummies, tau = 0.25, 0.50, 0.75;
   state-cluster bootstrap, 499 draws, seed 499.
W7 lead rule: any W2-W5 coefficient with p < 0.10 is re-run with AI(t+1) in place of AI(t-1).
Not run: Ch 10.5/18.3 trend language (writing only; paper_numbers row 18 already has Fang col. 6 + trend = -0.0419);
   Ch 13 DiD on tax breaks (data coded low confidence; staggered DiD already in prompt 13); Ch 15 lagged-DV IV (T too short);
   Ch 16 simultaneity (writing only); Ch 15.4 second-measure IV (exclusion fails: proxies measure different things).
Keep/drop rule: keep a method if it changes a reading or adds information the project lacks at low cost; otherwise drop.
