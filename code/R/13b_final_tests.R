#!/usr/bin/env Rscript
# 13b_final_tests.R: prompt 13, families F13-A, B, C, D, E, G (EXPERIMENTS.md 17.3-17.8). Every row post hoc (13).
# Usage: Rscript code/R/13b_final_tests.R --date YYYY-MM-DD --part A|B|C|D|E|G
# Output: results/<date>/final_tests/f13<part>_results.csv (one row per estimate; method tag + status), plus part-specific files.
source("code/R/09_common.R")
date_arg <- parse_date()
args <- commandArgs(trailingOnly=TRUE); PART <- if ("--part" %in% args) args[which(args=="--part")+1] else stop("--part required")
OUT <- file.path("results", date_arg, "final_tests"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
P11 <- "results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv"
IN <- c(P11, "data/f13_jobs_variants.csv", "data/f13_gasprice_fixed.csv", "data/f13_capacity_added.csv", "data/f13_energy_outcomes.csv",
        "data/f13_planned_monthly.csv", "data/f13_epoch_treatment.csv", "data/out/state_panel_2015_2025.csv", "data/extend_outcomes.csv",
        file.path(OUT, "f13h_attenuation.csv"))
need(IN)
TAG <- "post hoc (13)"
set.seed(499)

# ======================= data =======================
D <- fread(P11)
D <- merge(D, fread("data/f13_jobs_variants.csv")[, .(state, year, A2a, A2b, A2c, dc_break22)], by=c("state","year"), all.x=TRUE)
D <- merge(D, fread("data/f13_gasprice_fixed.csv")[, .(state, year, lnGasP_fix, gasprice_derived)], by=c("state","year"), all.x=TRUE)
CAP <- fread("data/f13_capacity_added.csv")
ov <- setdiff(intersect(names(D), names(CAP)), c("state","year")); if (length(ov)) D[, (ov) := NULL]  # 09-era add_solar_per1000 replaced by the EIA-860M version (17.0)
D <- merge(D, CAP[, !c("cap_total_mw_2015"), with=FALSE], by=c("state","year"), all.x=TRUE)
EN <- fread("data/f13_energy_outcomes.csv")[, .(state, year, ln_sales_com_pc, ln_sales_pc, ln_gen_total, gen_gas_mwh_e=gen_gas_mwh, share_gas, share_coal,
                                                price_res_c_kwh, price_com861_c_kwh, price_ind_c_kwh, ln_co2_power, net_imports)]
D <- merge(D, EN, by=c("state","year"), all.x=TRUE)
PN <- fread("data/out/state_panel_2015_2025.csv")[, .(state, year, g_tot=gen_total_mwh, g_wind=gen_wind_mwh, g_solar=gen_solar_mwh, g_hydro=gen_hydro_mwh,
                                                      g_geo=gen_geothermal_mwh, g_bio=gen_wood_mwh + gen_otherbio_mwh)]
D <- merge(D, PN, by=c("state","year"), all.x=TRUE); setorder(D, state, year)
for (f in c("wind","solar","hydro","geo","bio")) { g <- paste0("g_", f)
  D[, (paste0("sh_", f)) := get(g) / g_tot]; D[, (paste0("lng_", f)) := log(fifelse(get(g) > 0, get(g), NA_real_))] }
D[, ln_cum_battery := log(fifelse(cum_battery_mw > 0, cum_battery_mw, NA_real_))]
for (f in c("wind","solar","hydro","geothermal","biomass","battery","gas")) D[, (paste0("ln_add_", f)) := log(fifelse(get(paste0("add_", f, "_mw")) > 0, get(paste0("add_", f, "_mw")), NA_real_))]
for (v in c("A2a","A2b","A2c")) { D[, (paste0(v, "_l1")) := shift(get(v), 1), by=state]; D[, (paste0(v, "_f1")) := shift(get(v), -1), by=state] }

CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU")
DRV <- c("rps_target","drv_solar_lcoe","drv_wind_lcoe","drv_solar_itc","drv_wind_ptc","drv_gas_hh")
D3 <- c("lnHDD","lnCDD","pdsi")
SETS <- list(`ALL-13`=c(CF, DRV, D3, "lnGasP_fix", "D7_retail_trend"), OLD=c(CF, DRV, D3, "lnGasP", "D6_taxbreak", "D7_retail_trend"), CF=CF)
AIL <- list(A1=c("A1_lnpost_l1","A1_lnpost_f1"), A2b=c("A2b_l1","A2b_f1"), A5=c("A5_epri_l1","A5_epri_f1"), A7=c("A7_power_l1","A7_power_f1"),
            A2=c("A2_lnjobs_l1","A2_lnjobs_f1"), A2a=c("A2a_l1","A2a_f1"), A2c=c("A2c_l1","A2c_f1"))
S <- D[year %between% c(2018, 2024)]
LAM <- fread(file.path(OUT, "f13h_attenuation.csv"))
lam10 <- function(a) { a2 <- switch(a, jobs1000="A2", post1000="A1", a); v <- LAM[ai==a2, lambda_noise10]; if (length(v)) v else NA_real_ }

# ======================= helpers =======================
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]
R <- list()
fitm <- function(est, y, x, ctl, dd, fe="state + year", vc=~state) {
  f <- as.formula(paste(y, "~", paste(c(x, ctl), collapse=" + "), "|", fe))
  if (est != "ppml") return(feols(f, data=dd, vcov=vc))
  W <- character(0)  # X13-5: keep any warning fixest raises during a PPML fit
  m <- withCallingHandlers(fepois(f, data=dd, vcov=vc), warning=function(w) { W <<- c(W, conditionMessage(w)); invokeRestart("muffleWarning") })
  attr(m, "fitwarn") <- paste(unique(W), collapse=" | "); m }
rec <- function(fam, test, ai, y, est, ctrlset, role, mod, x, dd, note="") {
  base <- data.table(method=sprintf("f13_%s_%s_%s_%s_%s_%s_%s_cl-state", gsub("[^A-Za-z0-9-]", "", fam), test, ai, y, est, ctrlset, role),
                     family=fam, test=test, ai=ai, outcome=y, estimator=est, ctrlset=ctrlset, role=role)
  if (is.null(mod) || !(x %in% names(coef(mod)))) { R[[length(R)+1]] <<- cbind(base, data.table(status="FAILED", note=paste(TAG, note, "fit failed or AI term dropped"))); return(invisible(NULL)) }
  ct <- coeftable(mod); ci <- confint(mod)
  yy <- tryCatch(range(as.integer(dd$year[obs(mod)])), error=function(e) range(dd$year))
  ns <- tryCatch(length(unique(dd$state[obs(mod)])), error=function(e) uniqueN(dd$state))
  R[[length(R)+1]] <<- cbind(base, data.table(term=x, estimate=ct[x,1], se=ct[x,2], pval=ct[x,4], ci_lo=ci[x,1], ci_hi=ci[x,2], N=nobs(mod), n_states=ns,
                                              years=paste(yy, collapse="-"), status="ok", note=paste(TAG, note)))
  if (inherits(mod, "fixest") && identical(mod$method, "fepois")) {  # X13-5 support columns (estimation sample before fixef removal)
    yv <- dd[[y]]; nz <- !is.na(yv) & yv > 0
    R[[length(R)]][, `:=`(nz_states=uniqueN(dd$state[nz]), nz_obs=sum(nz), fe_removed_obs=mod$nobs_origin - nobs(mod),
                          converged=isTRUE(mod$convStatus), fit_warning=if (is.null(attr(mod, "fitwarn"))) "" else attr(mod, "fitwarn"))] }
  invisible(mod) }
safe <- function(expr) tryCatch(expr, error=function(e) { message("fit error: ", conditionMessage(e)); NULL })

# One registered test: main row (family), lead-rule pair, and the rows reported beside it
run_test <- function(fam, test, a, y, est, beside=list(), ctl_main="ALL-13", drop=character(0), dsrc=S, sides=c("OLD","CF")) {
  x <- AIL[[a]][1]; xf <- AIL[[a]][2]; ctl <- setdiff(SETS[[ctl_main]], drop)
  d1 <- smp(dsrc, c(y, x, ctl)); rec(fam, test, a, y, est, ctl_main, "main", safe(fitm(est, y, x, ctl, d1)), x, d1, if (length(drop)) paste("controls without", paste(drop, collapse=", ")) else "")
  d2 <- smp(dsrc, c(y, x, xf, ctl))
  rec(fam, test, a, y, est, ctl_main, "leadrule-lag", safe(fitm(est, y, x, ctl, d2)), x, d2, "AI(t-1) on the lead-check sample")
  rec(fam, test, a, y, est, ctl_main, "leadrule-lead", safe(fitm(est, y, xf, ctl, d2)), xf, d2, "AI(t+1) in place of AI(t-1), same sample")
  for (cs in sides) { c2 <- setdiff(SETS[[cs]], drop); d3 <- smp(dsrc, c(y, x, c2)); rec(fam, test, a, y, est, cs, "beside", safe(fitm(est, y, x, c2, d3)), x, d3,
                                                                                    if (cs=="OLD") "old gas-price sample (prompt 11 all controls)" else "Fang controls, full sample") }
  for (b in beside) { d4 <- smp(dsrc, c(b$y, x, ctl)); rec(fam, test, a, b$y, b$est, ctl_main, "beside-estimator", safe(fitm(b$est, b$y, x, ctl, d4)), x, d4, b$note) } }

finalize <- function(res) {
  res <- copy(res)
  res[role=="main" & status=="ok" & !is.na(family) & !grepl("display", family), qval := p.adjust(pval, "BH"), by=family]
  lr <- res[role %in% c("leadrule-lag","leadrule-lead") & status=="ok", .(family, test, ai, role, estimate, pval)]
  if (nrow(lr)) {
    w <- dcast(lr, family + test + ai ~ role, value.var=c("estimate","pval"))
    for (cc in c("estimate_leadrule-lag","estimate_leadrule-lead","pval_leadrule-lead")) if (!cc %in% names(w)) w[, (cc) := NA_real_]
    w <- w[, .(family, test, ai, lag_same_sample=`estimate_leadrule-lag`, lead_est=`estimate_leadrule-lead`, lead_p=`pval_leadrule-lead`)]
    w[, lead_rule_pass := !is.na(lead_est) & abs(lead_est) < 0.5 * abs(lag_same_sample) & lead_p >= 0.10]
    res <- merge(res, w, by=c("family","test","ai"), all.x=TRUE) }
  for (cc in c("lead_est","lead_p","lead_rule_pass","lag_same_sample")) if (!cc %in% names(res)) res[, (cc) := NA]
  res[, mde := 2.8 * (ci_hi - ci_lo) / 3.92]
  res[, lambda10 := sapply(ai, lam10)]
  res[, mde_over_lambda := fifelse(!is.na(lambda10) & lambda10 > 0, mde / lambda10, NA_real_)]
  res[, finding := role=="main" & status=="ok" & !is.na(qval) & qval < 0.10 & lead_rule_pass %in% TRUE]
  for (cc in c("nz_states","nz_obs","fe_removed_obs")) if (!cc %in% names(res)) res[, (cc) := NA_real_]
  for (cc in c("converged")) if (!cc %in% names(res)) res[, (cc) := NA]
  if (!"fit_warning" %in% names(res)) res[, fit_warning := NA_character_]
  # X13-5 (post hoc): PPML rows without enough support stay in the file but cannot be findings
  res[, insufficient_support := estimator=="ppml" & status=="ok" & !is.na(nz_obs) & (nz_states < 10 | nz_obs < 30 | converged %in% FALSE | (!is.na(fit_warning) & fit_warning != ""))]
  res[, review_abs_gt10 := status=="ok" & abs(estimate) > 10]
  res[role=="main" & is.na(lead_rule_pass), finding := FALSE]
  res[grepl("-pre$|display", family), finding := FALSE]  # 17.5: placebo-window rows and display blocks are never findings
  res[, finding_registered_rule := finding]  # finding under the 17.0 rule, before X13-5
  res[insufficient_support %in% TRUE, finding := FALSE]
  res }
save <- function(res, name) { res <- finalize(rbindlist(res, fill=TRUE)); fwrite(res, file.path(OUT, name));
  print(res[role=="main", .(family, test, ai, est=signif(estimate,3), p=round(pval,3), q=round(qval,3), N, ns=n_states, lead=signif(lead_est,3), lead_p=round(lead_p,3), pass=lead_rule_pass, finding, status)]); invisible(res) }

# ======================= F13-A by fuel =======================
if (PART == "A") {
  FU <- list(wind=c("wind","wind"), solar=c("solar","solar"), hydro=c("hydro","hydro"), biomass=c("bio","biomass"), geothermal=c("geo","geothermal"))
  for (a in c("A1","A2b","A5","A7")) { fam <- if (a=="A1") "F13-A" else paste0("F13-A-", a)
    for (f in names(FU)) { k <- FU[[f]]
      run_test(fam, paste0(f, "-share"), a, paste0("sh_", k[1]), "ols")
      run_test(fam, paste0(f, "-gen"), a, paste0("g_", k[1]), "ppml", list(list(y=paste0("lng_", k[1]), est="ols", note="log-OLS on positive generation")))
      run_test(fam, paste0(f, "-mwadded"), a, paste0("add_", k[2], "_mw"), "ppml", list(list(y=paste0("add_", k[2], "_per1000"), est="ols", note="OLS on MW per 1,000 MW of 2015 capacity"),
                                                                                    list(y=paste0("ln_add_", k[2]), est="ols", note="log-OLS on positive MW added"))) }
    run_test(fam, "battery-cum", a, "cum_battery_mw", "ppml", list(list(y="ln_cum_battery", est="ols", note="log-OLS on positive cumulative MW")))
    run_test(fam, "battery-mwadded", a, "add_battery_mw", "ppml", list(list(y="add_battery_per1000", est="ols", note="OLS on MW per 1,000 MW of 2015 capacity"))) }
  # ---- re-tests ----
  P9 <- main_panel(); eo <- fread("data/extend_outcomes.csv")[is_dc==0, .(state, year, ln_gen_wind)]
  P9 <- merge(P9, eo, by=c("state","year")); P9[, ln_gen_wind := wz(ln_gen_wind)]
  P9 <- merge(P9, D[, .(state, year, A2c_l1, A2c_f1)], by=c("state","year"), all.x=TRUE); setorder(P9, state, year)
  g9 <- fit_main("ln_gen_wind", "post_lag1", P9[!is.na(ln_gen_wind) & !is.na(post_lag1)])
  rec("F13-A-retest-gate", "R1-gate-nov7", "post1000", "ln_gen_wind", "ols", "ctrl4", "gate", g9, "post_lag1", P9[!is.na(ln_gen_wind) & !is.na(post_lag1)], "Nov 7 row re-run; must give -0.0477")
  cat("R1 gate (expect -0.0477):", round(coef(g9)[["post_lag1"]], 4), "\n"); stopifnot(abs(round(coef(g9)[["post_lag1"]], 4) + 0.0477) < 1e-4)
  r1 <- function(test, x, xf, fe, ai, note) { d1 <- P9[complete.cases(P9[, c("ln_gen_wind", x, CTRL4), with=FALSE])]
    rec("F13-A-retest", test, ai, "ln_gen_wind", "ols", "ctrl4", "main", safe(fit_main("ln_gen_wind", x, d1, fe=fe)), x, d1, note)
    d2 <- P9[complete.cases(P9[, c("ln_gen_wind", x, xf, CTRL4), with=FALSE])]
    rec("F13-A-retest", test, ai, "ln_gen_wind", "ols", "ctrl4", "leadrule-lag", safe(fit_main("ln_gen_wind", x, d2, fe=fe)), x, d2, "lead-check sample")
    rec("F13-A-retest", test, ai, "ln_gen_wind", "ols", "ctrl4", "leadrule-lead", safe(fit_main("ln_gen_wind", xf, d2, fe=fe)), xf, d2, "AI(t+1) in place") }
  r1("R1a-statetrends", "post_lag1", "post_lead1", "state[year] + year", "post1000", "09 spec + state linear trends")
  r1("R1b-campusjobs", "A2c_l1", "A2c_f1", "state + year", "A2c", "09 spec with campus-county jobs (ln, t-1) in place of postings")
  d0 <- smp(S, c("Y3_lnWS", "A2_lnjobs_l1", CF)); g2 <- fitm("ols", "Y3_lnWS", "A2_lnjobs_l1", CF, d0)
  rec("F13-A-retest-gate", "R2-gate-unadjusted", "A2", "Y3_lnWS", "ols", "CF", "gate", g2, "A2_lnjobs_l1", d0, "audit +0.4735 (p 0.029, N 356); same signal as paper_numbers row 82")
  cat("R2 gate (expect 0.4735):", round(coef(g2)[["A2_lnjobs_l1"]], 4), "\n")
  for (v in c("A2a","A2b","A2c")) run_test("F13-A-retest", paste0("R2-", v), v, "Y3_lnWS", "ols", ctl_main="CF", sides=character(0))
  save(R, "f13a_results.csv") }

# ======================= F13-B energy as a whole =======================
if (PART == "B") {
  OUTB <- list(list("comsales-pc","ln_sales_com_pc","ols"), list("totsales-pc","ln_sales_pc","ols"), list("totgen","ln_gen_total","ols"),
               list("gasgen","gen_gas_mwh_e","ppml"), list("gas-share","share_gas","ols"), list("coal-share","share_coal","ols"),
               list("price-res","price_res_c_kwh","ols"), list("price-com","price_com861_c_kwh","ols"), list("price-ind","price_ind_c_kwh","ols"),
               list("co2","ln_co2_power","ols"), list("netimports","net_imports","ols"))
  for (a in c("A1","A2b","A5","A7")) { fam <- if (a=="A1") "F13-B" else paste0("F13-B-", a)
    for (o in OUTB) { dr <- if (grepl("^price", o[[1]])) c("lnEP") else character(0)
      bes <- if (o[[3]]=="ppml") list(list(y="ln_gen_gas_b", est="ols", note="log-OLS on positive gas generation")) else list()
      if (o[[3]]=="ppml") S[, ln_gen_gas_b := log(fifelse(gen_gas_mwh_e > 0, gen_gas_mwh_e, NA_real_))]
      run_test(fam, o[[1]], a, o[[2]], o[[3]], bes, drop=dr) } }
  # ---- relevance check: 09 spec, pooled and VA/TX/GA slopes ----
  P9 <- main_panel(); eo <- fread("data/extend_outcomes.csv")[is_dc==0, .(state, year, ln_sales_com_pc)]
  P9 <- merge(P9, eo, by=c("state","year")); P9[, ln_sales_com_pc := wz(ln_sales_com_pc)]; setorder(P9, state, year)
  for (s in c("VA","TX","GA")) { P9[, (paste0("jl_", s)) := jobs_lag1 * (state==s)]; P9[, (paste0("jf_", s)) := jobs_lead1 * (state==s)] }
  relev <- function(xb, xs, role, dd) {
    m0 <- safe(fit_main("ln_sales_com_pc", xb, dd)); rec("F13-B-relevance", "pooled", "jobs1000", "ln_sales_com_pc", "ols", "ctrl4", role, m0, xb, dd, "09 relevance spec")
    m1 <- safe(fit_main("ln_sales_com_pc", c(xb, xs), dd)); if (is.null(m1)) return()
    for (i in 1:3) { s <- c("VA","TX","GA")[i]; b <- coef(m1)[c(xb, xs[i])]; V <- vcov(m1)[c(xb, xs[i]), c(xb, xs[i])]; e <- sum(b); se <- sqrt(sum(V)); df <- degrees_freedom(m1, "t")
      R[[length(R)+1]] <<- data.table(method=sprintf("f13_F13-B-relevance_slope-%s_jobs1000_ln_sales_com_pc_ols_ctrl4_%s_cl-state", s, role), family="F13-B-relevance",
        test=paste0("slope-", s), ai="jobs1000", outcome="ln_sales_com_pc", estimator="ols", ctrlset="ctrl4", role=role, term=paste(xb, "+", xs[i]), estimate=e, se=se,
        pval=2*pt(-abs(e/se), df), ci_lo=e - qt(.975, df)*se, ci_hi=e + qt(.975, df)*se, N=nobs(m1), n_states=uniqueN(dd$state), years=paste(range(dd$year), collapse="-"),
        status="ok", note=paste(TAG, "state slope = AI + AI x 1[state] (one model with VA, TX, GA interactions); lincom SE")) } }
  d1 <- P9[complete.cases(P9[, c("ln_sales_com_pc","jobs_lag1", CTRL4), with=FALSE])]; relev("jobs_lag1", paste0("jl_", c("VA","TX","GA")), "main", d1)
  d2 <- P9[complete.cases(P9[, c("ln_sales_com_pc","jobs_lag1","jobs_lead1", CTRL4), with=FALSE])]
  relev("jobs_lag1", paste0("jl_", c("VA","TX","GA")), "leadrule-lag", d2); relev("jobs_lead1", paste0("jf_", c("VA","TX","GA")), "leadrule-lead", d2)
  # side block: A2b with CF, 2018-2024 (not in BH)
  run_test("F13-B-relevance-A2b (display)", "pooled", "A2b", "ln_sales_com_pc", "ols", ctl_main="CF", sides=character(0))
  save(R, "f13b_results.csv") }

# ======================= F13-C leading indicators =======================
if (PART == "C") {
  PM <- fread("data/f13_planned_monthly.csv")[fuel %in% c("solar","wind","battery","gas")]
  PM[, `:=`(yr=as.integer(substr(month, 1, 4)), mo=as.integer(substr(month, 6, 7)))]
  A <- PM[, .(new_planned_mw=sum(new_planned_mw, na.rm=TRUE), new_canceled_mw=sum(new_canceled_mw, na.rm=TRUE)), by=.(state, fuel, year=yr)]
  St <- PM[mo==12, .(planned_stock_dec=sum(planned_stock_mw)), by=.(state, fuel, year=yr)]
  GR <- CJ(state=unique(D$state), fuel=c("solar","wind","battery","gas"), year=2018:2025)
  GR <- merge(merge(GR, A, by=c("state","fuel","year"), all.x=TRUE), St, by=c("state","fuel","year"), all.x=TRUE)
  # absent from an exhaustive inventory = 0 MW (not missing). 2018 "new" values are Feb-Dec only (no file before Jan 2018): outcome years start 2019.
  for (v in c("new_planned_mw","new_canceled_mw","planned_stock_dec")) GR[is.na(get(v)), (v) := 0]
  W <- dcast(GR, state + year ~ fuel, value.var=c("new_planned_mw","new_canceled_mw","planned_stock_dec"))
  fwrite(GR, file.path(OUT, "f13c_planned_annual.csv"))
  SC <- merge(S, W, by=c("state","year"), all.x=TRUE)[year >= 2019]
  for (win in list(list(fam="F13-C", yrs=c(2019, 2024)), list(fam="F13-C-pre", yrs=c(2019, 2021)))) { dd <- SC[year %between% win$yrs]
    for (o in c("new_planned_mw","new_canceled_mw","planned_stock_dec")) for (f in c("solar","wind","battery","gas"))
      run_test(win$fam, paste0(o, "-", f), "A1", paste0(o, "_", f), "ppml", dsrc=dd, sides=if (win$fam=="F13-C") "OLD" else character(0)) }
  save(R, "f13c_results.csv") }

# ======================= X13-6 (post hoc, prompt 13b): is the planned-wind association specific to the AI period? =======================
if (PART == "C-timing") {
  PM <- fread("data/f13_planned_monthly.csv")[fuel == "wind"]; PM[, yr := as.integer(substr(month, 1, 4))]
  A <- PM[, .(new_planned_mw_wind=sum(new_planned_mw, na.rm=TRUE)), by=.(state, year=yr)]
  dd <- merge(S[year %between% c(2019, 2024)], A, by=c("state","year"), all.x=TRUE); dd[is.na(new_planned_mw_wind), new_planned_mw_wind := 0]  # exhaustive inventory, as in F13-C
  dd[, post21 := as.integer(year >= 2022)]; dd[, ai_x_post := A1_lnpost_l1 * post21]
  ctl <- SETS[["ALL-13"]]; d1 <- smp(dd, c("new_planned_mw_wind", "A1_lnpost_l1", ctl))
  m <- fitm("ppml", "new_planned_mw_wind", c("A1_lnpost_l1", "ai_x_post"), ctl, d1)
  stopifnot(isTRUE(m$convStatus))
  ct <- coeftable(m); ci <- confint(m); V <- vcov(m); b <- coef(m)
  ps <- b[["A1_lnpost_l1"]] + b[["ai_x_post"]]; pse <- sqrt(V["A1_lnpost_l1","A1_lnpost_l1"] + V["ai_x_post","ai_x_post"] + 2*V["A1_lnpost_l1","ai_x_post"]); df <- degrees_freedom(m, "t")
  out <- data.table(method=c("f13_C-timing_wind_A1_l1_ppml_ALL-13_2019-2024_cl-state", "f13_C-timing_wind_A1_l1xpost21_ppml_ALL-13_2019-2024_cl-state", "f13_C-timing_wind_A1_l1_postslope_lincom"),
    family="F13-C-timing (X13-6, display)", term=c("AI(t-1), 2019-2021 slope", "AI(t-1) x 1[year >= 2022]", "AI(t-1), 2022-2024 slope (sum)"),
    estimate=c(b[["A1_lnpost_l1"]], b[["ai_x_post"]], ps), se=c(ct["A1_lnpost_l1",2], ct["ai_x_post",2], pse),
    pval=c(ct["A1_lnpost_l1",4], ct["ai_x_post",4], 2*pt(-abs(ps/pse), df)), ci_lo=c(ci["A1_lnpost_l1",1], ci["ai_x_post",1], ps - qt(.975, df)*pse),
    ci_hi=c(ci["A1_lnpost_l1",2], ci["ai_x_post",2], ps + qt(.975, df)*pse), N=nobs(m), n_states=uniqueN(d1$state[obs(m)]),
    nz_states=uniqueN(d1[new_planned_mw_wind > 0, state]), nz_obs=d1[, sum(new_planned_mw_wind > 0)], converged=m$convStatus, status="ok",
    note="post hoc (13b) X13-6: PPML, ALL-13, state + year FE, clustered by state; outcome years 2019-2024; post = 1[year >= 2022]")
  fwrite(out, file.path(OUT, "f13c_timing_wind.csv")); print(out[, .(term, est=round(estimate, 3), se=round(se, 3), p=round(pval, 3), N, n_states)]) }

# ======================= F13-D triple difference =======================
if (PART == "D") {
  EX <- unique(D[!is.na(epri_dc_pct_ec_2023), .(state, epri=epri_dc_pct_ec_2023)])
  pg <- dcast(D[year %in% c(2018, 2021), .(state, year, A1_lnpost)], state ~ year, value.var="A1_lnpost"); setnames(pg, c("state","p18","p21")); pg[, postgrowth := p21 - p18]
  L <- melt(CAP[year %between% c(2015, 2025), .(state, year, solar=add_solar_mw, wind=add_wind_mw, battery=add_battery_mw, gas=add_gas_mw, cap15=cap_total_mw_2015)],
            id.vars=c("state","year","cap15"), variable.name="fuel", value.name="mw")
  L[, `:=`(per1000=1000*mw/cap15, ren=as.integer(fuel != "gas"), post=as.integer(year >= 2023))]
  L <- merge(merge(L, EX, by="state", all.x=TRUE), pg[, .(state, postgrowth)], by="state", all.x=TRUE)
  ES <- list()
  ddd <- function(fam, test, ex, sub_f, est="ppml") {
    dd <- L[fuel %in% sub_f & !is.na(get(ex))]; dd[, treat := get(ex) * post * ren]
    y <- if (est=="ppml") "mw" else "per1000"
    m <- safe(fitm(est, y, "treat", character(0), dd, fe="state^year + state^fuel + fuel^year"))
    role <- if (est=="ppml") "main" else "beside-estimator"
    rec(fam, test, ex, y, est, "none", role, m, "treat", dd, sprintf("DDD; fuels %s; exposure %s; Post = year >= 2023", paste(sub_f, collapse="+"), ex))
    if (est != "ppml") return(invisible(NULL))
    # event study + lead (mean of k = 2020, 2021)
    ks <- setdiff(2015:2025, 2022); for (k in ks) dd[, (paste0("ev", k)) := get(ex) * ren * (year == k)]
    me <- safe(fitm("ppml", "mw", paste0("ev", ks), character(0), dd, fe="state^year + state^fuel + fuel^year"))
    if (is.null(me)) return(invisible(NULL))
    cf <- coef(me); V <- vcov(me); nm <- intersect(c("ev2020","ev2021"), names(cf))
    ld <- mean(cf[nm]); lse <- sqrt(sum(V[nm, nm]) / length(nm)^2); df <- degrees_freedom(me, "t")
    R[[length(R)+1]] <<- data.table(method=sprintf("f13_%s_%s_%s_mw_ppml_none_leadrule-lead_cl-state", fam, test, ex), family=fam, test=test, ai=ex, outcome="mw", estimator="ppml",
      ctrlset="none", role="leadrule-lead", term="mean(ev2020, ev2021)", estimate=ld, se=lse, pval=2*pt(-abs(ld/lse), df), ci_lo=ld-qt(.975,df)*lse, ci_hi=ld+qt(.975,df)*lse,
      N=nobs(me), n_states=uniqueN(dd$state), years="2015-2025", status="ok", note=paste(TAG, "event-study lead: mean of 2020 and 2021 coefficients (reference 2022)"))
    mm <- R[[length(R)-1]]; mm2 <- copy(mm); mm2[, `:=`(role="leadrule-lag", method=sub("_main_", "_leadrule-lag_", method), note=paste(TAG, "DDD theta (lag side of the rule)"))]
    R[[length(R)+1]] <<- mm2
    ES[[length(ES)+1]] <<- data.table(family=fam, test=test, exposure=ex, k=as.integer(sub("ev", "", names(cf))), estimate=cf, se=sqrt(diag(V)), N=nobs(me))
    saveRDS(list(beta=cf, sigma=V, k=as.integer(sub("ev", "", names(cf)))), file.path(OUT, sprintf("f13d_es_%s_%s_%s.rds", fam, test, ex))) }
  for (spec in list(list("F13-D", "epri"), list("F13-D-postings", "postgrowth"))) {
    for (tt in list(list("pooled", c("solar","wind","battery","gas")), list("solar", c("solar","gas")), list("wind", c("wind","gas")), list("battery", c("battery","gas")))) {
      ddd(spec[[1]], tt[[1]], spec[[2]], tt[[2]], "ppml"); ddd(spec[[1]], tt[[1]], spec[[2]], tt[[2]], "ols") } }
  fwrite(rbindlist(ES), file.path(OUT, "f13d_event_study.csv"))
  save(R, "f13d_results.csv") }

# ======================= F13-E staggered DiD =======================
if (PART == "E") {
  suppressPackageStartupMessages(library(did))
  TR <- fread("data/f13_epoch_treatment.csv")
  GS <- fread("data/out/state_panel_2015_2025.csv")[, .(state, year, sh_gas=gen_gas_mwh / gen_total_mwh)]
  E <- merge(D[year %between% c(2015, 2025), .(state, year, add_solar_per1000, add_wind_per1000, add_battery_per1000, add_gas_per1000, sh_wind, sh_solar)],
             GS, by=c("state","year")); setorder(E, state, year)
  E <- merge(E, TR[, .(state, cohort=first_year_100mw)], by="state", all.x=TRUE); E[is.na(cohort), cohort := 0L]
  E[, sid := as.integer(factor(state))]
  OUTS <- c("add_solar_per1000","add_wind_per1000","add_battery_per1000","add_gas_per1000","sh_wind","sh_solar","sh_gas")
  EV <- list()
  mean_if <- function(ag, es) { i <- which(ag$egt %in% es); if (!length(i)) return(c(NA, NA))
    IF <- ag$inf.function$dynamic.inf.func.e[, i, drop=FALSE]; psi <- rowMeans(IF); c(mean(ag$att.egt[i]), sqrt(mean(psi^2) / length(psi))) }
  for (cg in c("nevertreated","notyettreated")) {
    dd <- if (cg=="nevertreated") E[cohort %in% c(0L, 2023L, 2024L, 2025L)] else copy(E)  # not-yet-treated check: 2026+ cohorts kept with their dates
    fam <- if (cg=="nevertreated") "F13-E" else "F13-E-notyet (display)"
    for (y in OUTS) {
      d2 <- dd[!is.na(get(y))]; full <- d2[, .N, by=state][N == 11, state]; d2 <- d2[state %in% full]
      g <- safe(att_gt(yname=y, tname="year", idname="sid", gname="cohort", data=as.data.frame(d2), control_group=cg, base_period="universal",
                       clustervars="sid", bstrap=TRUE, biters=999, allow_unbalanced_panel=FALSE))
      if (is.null(g)) { R[[length(R)+1]] <- data.table(method=sprintf("f13_%s_%s_cs_%s", gsub("[^A-Za-z0-9-]", "", fam), y, cg), family=fam, test=y, ai="epoch100mw", outcome=y,
                                                       estimator="cs", role="main", status="FAILED", note=paste(TAG, "att_gt failed")); next }
      s1 <- aggte(g, type="simple", na.rm=TRUE); dy <- aggte(g, type="dynamic", na.rm=TRUE)
      ns <- uniqueN(d2$state); ntr <- uniqueN(d2[cohort %in% 2023:2025, state])
      R[[length(R)+1]] <- data.table(method=sprintf("f13_%s_%s_cs-simple_%s_cl-state", gsub("[^A-Za-z0-9-]", "", fam), y, cg), family=fam, test=y, ai="epoch100mw", outcome=y,
        estimator="cs", ctrlset="none", role="main", term="ATT (simple)", estimate=s1$overall.att, se=s1$overall.se, pval=2*pnorm(-abs(s1$overall.att/s1$overall.se)),
        ci_lo=s1$overall.att - 1.96*s1$overall.se, ci_hi=s1$overall.att + 1.96*s1$overall.se, N=nrow(d2), n_states=ns, years="2015-2025", status="ok",
        note=paste(TAG, sprintf("Callaway-Sant'Anna, %s control, universal base, %d treated states", cg, ntr)))
      lm_ <- mean_if(dy, c(-3, -2))
      R[[length(R)+1]] <- data.table(method=sprintf("f13_%s_%s_cs-lead_%s_cl-state", gsub("[^A-Za-z0-9-]", "", fam), y, cg), family=fam, test=y, ai="epoch100mw", outcome=y,
        estimator="cs", ctrlset="none", role="leadrule-lead", term="mean ATT e=-3,-2", estimate=lm_[1], se=lm_[2], pval=2*pnorm(-abs(lm_[1]/lm_[2])),
        ci_lo=lm_[1]-1.96*lm_[2], ci_hi=lm_[1]+1.96*lm_[2], N=nrow(d2), n_states=ns, years="2015-2025", status="ok", note=paste(TAG, "pre-period mean (lead side of the rule)"))
      R[[length(R)+1]] <- copy(R[[length(R)-1]])[, `:=`(role="leadrule-lag", method=sub("cs-simple", "cs-simple-lagside", method))]
      EV[[length(EV)+1]] <- data.table(family=fam, outcome=y, estimator="cs", control=cg, e=dy$egt, estimate=dy$att.egt, se=dy$se.egt)
      if (cg=="nevertreated") saveRDS(list(dy=dy), file.path(OUT, sprintf("f13e_cs_dynamic_%s.rds", y)))
      if (cg=="nevertreated") { # Sun-Abraham on the same sample
        d3 <- copy(d2); d3[, coh_sa := fifelse(cohort == 0L, 10000L, cohort)]
        m <- safe(feols(as.formula(paste(y, "~ sunab(coh_sa, year, ref.p = -1) | state + year")), data=d3, vcov=~state))
        if (!is.null(m)) { a <- summary(m, agg="ATT"); ct <- coeftable(a)["ATT", ]; df <- degrees_freedom(m, "t")
          R[[length(R)+1]] <- data.table(method=sprintf("f13_F13-E-SA_%s_sunab-att_never_cl-state", y), family="F13-E-SA", test=y, ai="epoch100mw", outcome=y, estimator="sunab",
            ctrlset="none", role="main", term="ATT", estimate=ct[1], se=ct[2], pval=ct[4], ci_lo=ct[1]-qt(.975,df)*ct[2], ci_hi=ct[1]+qt(.975,df)*ct[2], N=nobs(m), n_states=ns,
            years="2015-2025", status="ok", note=paste(TAG, "Sun-Abraham, never-treated coded 10000, ref e=-1"))
          cf <- coef(m); V <- vcov(m); ag <- tryCatch(aggregate(m, agg=c(lead="year::-[23]:cohort")), error=function(e) NULL)
          if (!is.null(ag)) { le <- ag[1, 1]; lse <- ag[1, 2]
            R[[length(R)+1]] <- data.table(method=sprintf("f13_F13-E-SA_%s_sunab-lead_never_cl-state", y), family="F13-E-SA", test=y, ai="epoch100mw", outcome=y, estimator="sunab",
              ctrlset="none", role="leadrule-lead", term="cohort-weighted mean e=-3,-2 (fixest aggregate)", estimate=le, se=lse, pval=2*pt(-abs(le/lse), df), ci_lo=le-qt(.975,df)*lse, ci_hi=le+qt(.975,df)*lse,
              N=nobs(m), n_states=ns, years="2015-2025", status="ok", note=paste(TAG, "pre-period mean"))
            R[[length(R)+1]] <- copy(R[[length(R)-1]])[, `:=`(role="leadrule-lag", method=sub("sunab-att", "sunab-att-lagside", method))] }
          ii <- grepl("^year::", names(cf)); EV[[length(EV)+1]] <- data.table(family="F13-E-SA", outcome=y, estimator="sunab", control="never", e=as.integer(sub("year::", "", names(cf)[ii])),
                                                                            estimate=cf[ii], se=coeftable(m)[ii, 2]) } } } }
  fwrite(rbindlist(EV, fill=TRUE), file.path(OUT, "f13e_event_study.csv"))
  save(R, "f13e_results.csv") }

# ======================= F13-G market signals =======================
if (PART == "G") {
  suppressPackageStartupMessages(library(sandwich))
  LOGF <- fread("data/raw/markets/fred_download_log.csv")
  M <- rbindlist(lapply(LOGF$series_id, function(s) { x <- fread(sprintf("data/raw/markets/fred_%s.csv", s)); setnames(x, c("date","v")); x[, v := suppressWarnings(as.numeric(v))]
    x[!is.na(v)][, `:=`(series_id=s)] }))
  M[, date := as.IDate(date)]; LAB <- LOGF[, .(series_id, label)]
  IDX <- setdiff(LOGF$series_id, c("DHHNGSP","IPG2211A2N","CUSR0000SEHF01"))
  MK <- "NASDAQNQUSB"
  W <- dcast(M[series_id %in% IDX], date ~ series_id, value.var="v"); setorder(W, date)
  RT <- copy(W); for (s in IDX) RT[, (s) := c(NA, diff(log(get(s))))]
  # ---- reproduce audit tables ----
  au <- fread("data/audit_2026-12-02/ai_news_event_days.csv")
  rp <- rbindlist(lapply(seq_len(nrow(au)), function(i) { d <- as.IDate(au$date[i]); s <- au$series_id[i]; w <- W[date <= d][order(-date)][1:2]
    r <- 100 * (w[[s]][1] / w[[s]][2] - 1); rm <- 100 * (w[[MK]][1] / w[[MK]][2] - 1)
    data.table(table="ai_news_event_days", item=paste(au$event[i], s), expected=au$market_adjusted_pct[i], observed=round(r - rm, 2)) }))
  ic <- fread("data/audit_2026-12-02/index_change.csv")
  lv <- function(s, d) { x <- W[date <= as.IDate(d) & !is.na(get(s))]; tail(x[[s]], 1) }
  first18 <- function(s) { x <- W[date >= as.IDate("2018-01-01") & !is.na(get(s))]; x[[s]][1] }
  last_ <- function(s) { x <- W[!is.na(get(s))]; tail(x[[s]], 1) }
  rp2 <- rbindlist(lapply(seq_len(nrow(ic)), function(i) { s <- ic$series_id[i]
    data.table(table="index_change", item=s, expected=c(ic$pct_since_chatgpt[i], ic$pct_2018_to_nov2022[i]),
               observed=c(round(100*(last_(s)/lv(s, "2022-11-30") - 1), 1), round(100*(lv(s, "2022-11-30")/first18(s) - 1), 1))) }))
  fl <- fread("data/audit_2026-12-02/ai_factor_loadings.csv")
  load_fit <- function(s, semi, d0, d1, form) { x <- RT[date >= as.IDate(d0) & date <= as.IDate(d1), .(y=get(s), m=get(MK), z=get(semi) - get(MK))][, .SD[complete.cases(.SD)]]
    if (form=="excess") coef(lm(I(y - m) ~ z, x))[["z"]] else coef(lm(y ~ m + z, x))[["z"]] }
  cand <- CJ(semi=c("NASDAQNQUSB10102010","NASDAQSOX"), form=c("excess","with_market"))
  cand[, err := sapply(seq_len(.N), function(j) mean(abs(sapply(seq_len(nrow(fl)), function(i) load_fit(fl$series_id[i], semi[j], "2018-01-01", "2022-11-30", form[j])) - fl$ai_loading_2018_2022)))]
  best <- cand[which.min(err)]; print(cand)
  rp3 <- rbindlist(lapply(seq_len(nrow(fl)), function(i) data.table(table="ai_factor_loadings", item=fl$series_id[i], expected=c(fl$ai_loading_2018_2022[i], fl$ai_loading_2023_2026[i]),
    observed=round(c(load_fit(fl$series_id[i], best$semi, "2018-01-01", "2022-11-30", best$form), load_fit(fl$series_id[i], best$semi, "2022-12-01", "2026-12-31", best$form)), 3))))
  REP <- rbindlist(list(rp, rp2, rp3)); REP[, match := !is.na(expected) & !is.na(observed) & abs(expected - observed) <= fifelse(table=="ai_factor_loadings", 0.0015, 0.051)]
  REP[, method := sprintf("f13_G_reproduce_%s", table)]; fwrite(REP, file.path(OUT, "f13g_reproduce_audit.csv"))
  cat("audit reproduction:", sum(REP$match), "of", nrow(REP), "match; loading spec:", best$semi, best$form, "\n")
  # ---- event study ----
  EVD <- c("2022-11-30","2023-05-25","2024-09-20","2025-01-27"); SEC <- setdiff(IDX, MK); ER <- list()
  for (ev in EVD) { i0 <- which(RT$date >= as.IDate(ev))[1]
    for (s in SEC) { est <- RT[(i0 - 30 - 249):(i0 - 30), .(y=get(s), m=get(MK))][, .SD[complete.cases(.SD)]]
      if (nrow(est) < 200) { ER[[length(ER)+1]] <- data.table(event=ev, series_id=s, window=c("[0]","[0,+1]","[-1,+1]"), status="FAILED", note=paste(TAG, "fewer than 200 estimation days")); next }
      mm <- lm(y ~ m, est); sig <- summary(mm)$sigma
      ar <- function(j) RT[[s]][j] - (coef(mm)[1] + coef(mm)[2] * RT[[MK]][j])
      for (wn in list(list("[0]", 0, 0), list("[0,+1]", 0, 1), list("[-1,+1]", -1, 1))) { js <- (i0 + wn[[2]]):(i0 + wn[[3]]); car <- sum(sapply(js, ar)); L <- length(js); t <- car / (sig * sqrt(L))
        ER[[length(ER)+1]] <- data.table(event=ev, series_id=s, window=wn[[1]], car_pct=100*car, t_stat=t, pval=2*pt(-abs(t), nrow(est) - 2), beta_mkt=coef(mm)[2], sigma_pct=100*sig,
                                         est_days=nrow(est), status="ok", note=paste(TAG, "market model on 250 trading days ending 30 days before the event; log returns")) } } }
  ER <- rbindlist(ER, fill=TRUE); ER <- merge(ER, LAB, by="series_id")
  ER[status=="ok", qval := p.adjust(pval, "BH"), by=.(event, window)]
  ER[, `:=`(family=sprintf("F13-G-event-%s-%s", event, window), method=sprintf("f13_G_event_%s_%s_%s_marketmodel250", event, gsub("[^0-9+-]", "", window), series_id))]
  fwrite(ER, file.path(OUT, "f13g_event_study.csv"))
  # ---- loadings and Chow break ----
  CH <- list()
  for (frm in c("excess","with_market")) for (s in setdiff(SEC, best$semi)) { x <- RT[date >= as.IDate("2018-01-01"), .(date, y=get(s), m=get(MK), z=get(best$semi) - get(MK))][, .SD[complete.cases(.SD)]]
    x[, post := as.integer(date >= as.IDate("2022-12-01"))]
    f <- if (frm=="excess") lm(I(y - m) ~ z * post, x) else lm(y ~ m * post + z * post, x)
    V <- NeweyWest(f, lag=10, prewhite=FALSE); zn <- intersect(c("z:post","post:z"), names(coef(f)))[1]; b <- coef(f)[[zn]]; se <- sqrt(V[zn, zn])
    CH[[length(CH)+1]] <- data.table(series_id=s, form=frm, loading_pre=coef(f)[["z"]], loading_post=coef(f)[["z"]] + b, break_est=b, se_nw=se, t=b/se, pval=2*pnorm(-abs(b/se)), N=nrow(x),
      status="ok", family=if (frm=="excess") "F13-G-chow" else "F13-G-chow-withmarket (display)",
      note=paste(TAG, sprintf("daily %s on (%s - market); Newey-West 10 lags; break at 2022-12-01; %s", if (frm=="excess") "r_i - r_m" else "r_i with r_m as a regressor", best$semi,
        if (frm=="excess") "registered form (17.8)" else "form that reproduces the audit loadings (X13-3); display, BH within this block only"))) }
  CH <- merge(rbindlist(CH), LAB, by="series_id"); CH[, qval := p.adjust(pval, "BH"), by=family]; CH[, method := sprintf("f13_G_chow_%s_%s_neweywest10", series_id, form)]
  fwrite(CH, file.path(OUT, "f13g_chow.csv"))
  RL <- list(); x <- RT[date >= as.IDate("2017-01-01")]
  for (s in c("NASDAQNQUSB65","NASDAQNQUSB65101010","NASDAQCELS","NASDAQNQUSB10","NASDAQNQUSB60")) { y <- x[[s]] - x[[MK]]; z <- x[[best$semi]] - x[[MK]]; ok <- complete.cases(y, z)
    yy <- y[ok]; zz <- z[ok]; dd <- x$date[ok]; for (j in seq(250, length(yy), by=5)) { k <- (j-249):j; RL[[length(RL)+1]] <- data.table(series_id=s, date=dd[j], loading=cov(yy[k], zz[k])/var(zz[k])) } }
  fwrite(merge(rbindlist(RL), LAB, by="series_id"), file.path(OUT, "f13g_rolling_loadings.csv"))
  # ---- lead-lag with physical series (monthly) ----
  MO <- M[series_id %in% c("NASDAQNQUSB65","NASDAQNQUSB65101010","NASDAQCELS","NASDAQNQUSB10102010","NASDAQNQUSB10"), .(v=tail(v, 1)), by=.(series_id, ym=format(date, "%Y-%m"))]
  setorder(MO, series_id, ym); MO[, dlog := c(NA, diff(log(v))), by=series_id]
  ph <- M[series_id %in% c("IPG2211A2N","CUSR0000SEHF01"), .(series_id, ym=format(date, "%Y-%m"), v)]; setorder(ph, series_id, ym); ph[, x := c(NA, diff(log(v))), by=series_id]
  op <- readxl::read_excel("data/eia/eia_generators_sep2026.xlsx", sheet="Operating", skip=2); op <- as.data.table(op)
  op <- op[, .(mw=as.numeric(`Nameplate Capacity (MW)`), esc=`Energy Source Code`, pm=`Prime Mover Code`, y=as.integer(`Operating Year`), m=as.integer(`Operating Month`), st=`Plant State`)][!is.na(y) & st != "PR"]
  op[, fuel := fifelse(esc=="SUN","solar", fifelse(esc=="WND","wind", fifelse(esc=="MWH" | pm=="BA","battery", fifelse(esc=="NG","gas","other"))))]
  cap_m <- op[fuel != "other" & y >= 2017, .(x=sum(mw, na.rm=TRUE)), by=.(series_id=paste0("MWadded_", fuel), ym=sprintf("%d-%02d", y, m))]
  PH <- rbind(ph[, .(series_id, ym, x)], cap_m)
  LL <- list()
  for (s in unique(MO$series_id)) for (p in unique(PH$series_id)) for (k in c(-6, -3, 0, 3, 6)) {
    a <- MO[series_id==s, .(ym, d=dlog)]; b <- PH[series_id==p, .(ym, x)]
    z <- merge(b, a[, .(ym, d)], by="ym"); setorder(z, ym); z[, d_k := shift(d, k)]  # k > 0: index change k months earlier
    z <- z[ym >= "2018-01" & ym <= "2026-09"][complete.cases(z[ym >= "2018-01" & ym <= "2026-09", .(x, d_k)])]
    if (nrow(z) < 24) next
    f <- lm(x ~ d_k, z); V <- NeweyWest(f, lag=6, prewhite=FALSE); se <- sqrt(V["d_k","d_k"])
    LL[[length(LL)+1]] <- data.table(index=s, physical=p, k_months=k, slope=coef(f)[["d_k"]], se_nw=se, t=coef(f)[["d_k"]]/se, corr=cor(z$x, z$d_k), N=nrow(z),
                                     status="ok", note=paste(TAG, "descriptive; k > 0 means the index change leads the physical series by k months; Newey-West 6 lags")) }
  LL <- rbindlist(LL); LL[, method := sprintf("f13_G_leadlag_%s_%s_k%+d", index, physical, k_months)]
  fwrite(merge(LL, LAB, by.x="index", by.y="series_id"), file.path(OUT, "f13g_leadlag.csv"))
  print(ER[status=="ok" & window=="[0]", .(event, label, car=round(car_pct,2), t=round(t_stat,2), q=round(qval,3))][order(event, -abs(t))][, head(.SD, 4), by=event])
  print(CH[, .(family, label, pre=round(loading_pre,3), post=round(loading_post,3), p=round(pval,4), q=round(qval,4))]) }
cat("done 13b part", PART, "\n")
