#!/usr/bin/env Rscript
# 13c_advanced.R: prompt 13, family F13-F advanced robustness (EXPERIMENTS.md 17.9). Every row post hoc (13). Run last.
# Usage: Rscript code/R/13c_advanced.R --date YYYY-MM-DD --part base|F1|F2|F3|F4|F56|F7|F8|F9|F10|collect
# Each part writes results/<date>/final_tests/f13f_<part>.csv; "collect" adds BH q, the lead rule, MDE and MDE/lambda and writes f13f_results.csv.
source("code/R/09_common.R")
date_arg <- parse_date()
args <- commandArgs(trailingOnly=TRUE); PART <- if ("--part" %in% args) args[which(args=="--part")+1] else stop("--part required")
OUT <- file.path("results", date_arg, "final_tests"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
P11 <- "results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv"
need(c(P11, "data/f13_gasprice_fixed.csv", "data/f13_epoch_treatment.csv", "data/ff11b_iso.csv", "data/out/state_centroids_land.csv", file.path(OUT, "f13h_attenuation.csv")))
TAG <- "post hoc (13)"; set.seed(499)

# ======================= data =======================
D <- fread(P11)
D <- merge(D, fread("data/f13_gasprice_fixed.csv")[, .(state, year, lnGasP_fix)], by=c("state","year"), all.x=TRUE)
ISO <- fread("data/ff11b_iso.csv")[, .(state, iso)]
CEN <- fread("data/out/state_centroids_land.csv"); setnames(CEN, names(CEN)[1], "state"); CEN <- CEN[, .(state, lat, lon)]
D <- merge(merge(D, ISO, by="state", all.x=TRUE), CEN, by="state", all.x=TRUE); setorder(D, state, year)
CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU")
ALL13 <- c(CF, "rps_target","drv_solar_lcoe","drv_wind_lcoe","drv_solar_itc","drv_wind_ptc","drv_gas_hh", "lnHDD","lnCDD","pdsi", "lnGasP_fix", "D7_retail_trend")
H <- main_panel()
H <- merge(H, unique(D[, .(state, division, iso, lat, lon, epri_dc_pct_ec_2023)]), by="state", all.x=TRUE)
H <- merge(H, D[, .(state, year, lnPet_l1, lnDist_l1)], by=c("state","year"), all.x=TRUE); setorder(H, state, year)
DAT <- list(P=D, H=H)
BASES <- list(
  P1=list(d="P", y="Y3_lnWS", x="A1_lnpost_l1", xf="A1_lnpost_f1", x0="A1_lnpost", ctl=ALL13, cov=CF, ai="A1", yrs=c(2018, 2024)),
  P2=list(d="P", y="Y1_lnET", x="A1_lnpost_l1", xf="A1_lnpost_f1", x0="A1_lnpost", ctl=ALL13, cov=CF, ai="A1", yrs=c(2018, 2024)),
  P3=list(d="P", y="Y5_lnGas", x="A1_lnpost_l1", xf="A1_lnpost_f1", x0="A1_lnpost", ctl=ALL13, cov=CF, ai="A1", yrs=c(2018, 2024)),
  H_ec=list(d="H", y="ln_ec", x="jobs_lag1", xf="jobs_lead1", x0="ai_dc_per1000", ctl=CTRL4, cov=CTRL4, ai="jobs1000", yrs=c(2015, 2025)),
  H_ee=list(d="H", y="ln_ee", x="jobs_lag1", xf="jobs_lead1", x0="ai_dc_per1000", ctl=CTRL4, cov=CTRL4, ai="jobs1000", yrs=c(2015, 2025)),
  H_rs=list(d="H", y="renew_share", x="jobs_lag1", xf="jobs_lead1", x0="ai_dc_per1000", ctl=CTRL4, cov=CTRL4, ai="jobs1000", yrs=c(2015, 2025)))
bdat <- function(b) DAT[[b$d]][year %between% b$yrs]
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]

# ======================= helpers =======================
R <- list()
row0 <- function(fam, test, b, est, role, ...) data.table(method=sprintf("f13_%s_%s_%s_%s_%s_%s", gsub("[^A-Za-z0-9-]", "", fam), test, b$ai, b$y, est, role),
                                                          family=fam, test=test, ai=b$ai, outcome=b$y, estimator=est, role=role, ...)
add <- function(fam, test, b, est, role, estimate, se, pval, ci_lo, ci_hi, N, n_states, note, term="AI", years=paste(b$yrs, collapse="-"), status="ok")
  R[[length(R)+1]] <<- row0(fam, test, b, est, role, term=term, estimate=estimate, se=se, pval=pval, ci_lo=ci_lo, ci_hi=ci_hi, N=N, n_states=n_states,
                            years=years, status=status, note=paste(TAG, note))
fail <- function(fam, test, b, est, role, note) R[[length(R)+1]] <<- row0(fam, test, b, est, role, status="FAILED", note=paste(TAG, note))
add_fx <- function(fam, test, b, role, m, x, dd, note, est="ols") {
  if (is.null(m) || !(x %in% names(coef(m)))) return(fail(fam, test, b, est, role, paste(note, "- fit failed or AI term dropped")))
  ct <- coeftable(m); ci <- confint(m)
  add(fam, test, b, est, role, ct[x,1], ct[x,2], ct[x,4], ci[x,1], ci[x,2], nobs(m), length(unique(dd$state[obs(m)])), note, term=x) }
safe <- function(expr) tryCatch(expr, error=function(e) { message("fit error: ", conditionMessage(e)); NULL })
ff <- function(y, x, ctl, dd, fe="state + year", vc=~state) feols(as.formula(paste(y, "~", paste(c(x, ctl), collapse=" + "), "|", fe)), data=dd, vcov=vc)
lin <- function(m, a, bb) { V <- vcov(m); e <- coef(m)[[a]] - coef(m)[[bb]]; se <- sqrt(V[a,a] + V[bb,bb] - 2*V[a,bb]); df <- degrees_freedom(m, "t")
  c(e, se, 2*pt(-abs(e/se), df), e - qt(.975, df)*se, e + qt(.975, df)*se) }
save_part <- function() { fwrite(rbindlist(R, fill=TRUE), file.path(OUT, sprintf("f13f_%s.csv", PART))); print(rbindlist(R, fill=TRUE)[, .(family, test, role, est=signif(estimate, 3), p=round(pval, 3), N, n_states, status)]) }

# ======================= base reference rows =======================
if (PART == "base") for (bn in names(BASES)) { b <- BASES[[bn]]; dd <- smp(bdat(b), c(b$y, b$x, b$ctl))
  add_fx("F13-F-ref", paste0("base_", bn), b, "main-ref", safe(ff(b$y, b$x, b$ctl, dd)), b$x, dd, "base design re-run (reference row, no BH)") }

# ======================= F1 interactive FE (fect) =======================
if (PART == "F1") { suppressPackageStartupMessages(library(fect))
  ep <- unique(D[!is.na(epri_dc_pct_ec_2023), .(state, epri=epri_dc_pct_ec_2023)]); thr <- 5.435
  cat("EPRI listed states:", nrow(ep), "| 75th pct:", round(quantile(ep$epri, .75), 3), "| treated (>= 5.435):", paste(ep[epri >= thr, state], collapse=" "), "\n")
  for (bn in names(BASES)) { b <- BASES[[bn]]; test <- paste0("F1-fect_", bn)
    dd <- merge(bdat(b), ep, by="state")[, Dt := as.integer(epri >= thr & year >= 2023)]
    dd <- as.data.frame(smp(dd, c(b$y, b$cov, "Dt"))); f <- as.formula(paste(b$y, "~ Dt +", paste(b$cov, collapse=" + ")))
    cv <- safe(fect(f, data=dd, index=c("state","year"), method="ife", CV=TRUE, r=c(1, 3), se=FALSE, seed=499))
    if (is.null(cv)) { fail("F13-F", test, b, "fect-ife", "main", sprintf("fect cross-validation not possible: treated states have %d pre-2023 years, CV needs min.T0 + cv.nobs = 8 (fect defaults)", 2023 - b$yrs[1])); next }
    r <- cv$r.cv
    m <- safe(fect(f, data=dd, index=c("state","year"), method="ife", CV=FALSE, r=r, se=TRUE, nboots=200, vartype="bootstrap", seed=499, parallel=FALSE))
    pl <- safe(fect(f, data=dd, index=c("state","year"), method="ife", CV=FALSE, r=r, se=TRUE, nboots=200, vartype="bootstrap", seed=499, parallel=FALSE,
                    placeboTest=TRUE, placebo.period=c(-2, 0)))
    ns <- length(unique(dd$state)); note <- sprintf("fect IFE, r = %d by CV over 1-3; D = 1[EPRI share >= 5.435%%] x 1[year >= 2023]; %d treated states; bootstrap 200 by state", r, length(unique(dd$state[dd$Dt == 1])))
    if (is.null(m)) { fail("F13-F", test, b, "fect-ife", "main", "fect estimation failed"); next }
    a <- m$est.avg; add("F13-F", test, b, "fect-ife", "main", a[1,"ATT.avg"], a[1,"S.E."], a[1,"p.value"], a[1,"CI.lower"], a[1,"CI.upper"], nrow(dd), ns, note, term="ATT (avg)")
    add("F13-F", test, b, "fect-ife", "leadrule-lag", a[1,"ATT.avg"], a[1,"S.E."], a[1,"p.value"], a[1,"CI.lower"], a[1,"CI.upper"], nrow(dd), ns, "ATT (lag side of the rule)", term="ATT (avg)")
    if (is.null(pl) || is.null(pl$est.placebo)) fail("F13-F", test, b, "fect-ife", "leadrule-lead", "fect placebo test failed") else {
      p <- pl$est.placebo; add("F13-F", test, b, "fect-ife", "leadrule-lead", p[1,"Coef"], p[1,"S.E."], p[1,"p.value"], p[1,"CI.lower"], p[1,"CI.upper"], nrow(dd), ns,
                               "fect placebo test, placebo periods -2..0 before 2023", term="ATT placebo") } } }

# ======================= F2 synthetic DiD =======================
if (PART == "F2") { suppressPackageStartupMessages(library(synthdid))
  TR <- fread("data/f13_epoch_treatment.csv"); never <- setdiff(unique(D$state), TR$state)
  sdid <- function(dd, y, tr, t0) { dd <- dd[state %in% c(never, tr), .(state, year, yy=get(y))]
    yrs <- sort(unique(dd[state == tr & !is.na(yy), year])); dd <- dd[year %in% yrs]
    full <- dd[!is.na(yy), .N, by=state][N == length(yrs), state]; dd <- dd[state %in% full]
    if (!(tr %in% full)) return(NULL)
    dd[, W := as.integer(state == tr & year >= t0)]
    pm <- panel.matrices(as.data.frame(dd), unit="state", time="year", outcome="yy", treatment="W")
    e <- synthdid_estimate(pm$Y, pm$N0, pm$T0); se <- sqrt(vcov(e, method="placebo"))[1, 1]
    list(est=as.numeric(e), se=se, N=nrow(dd), ns=uniqueN(dd$state), yrs=paste(range(dd$year), collapse="-")) }
  for (bn in names(BASES)) { b <- BASES[[bn]]; yr2 <- c(b$yrs[1], min(b$yrs[2], 2024))
    for (tr in c("VA","GA")) { test <- sprintf("F2-synthdid-%s_%s", tr, bn); dd <- DAT[[b$d]][year %between% yr2]
      r1 <- safe(sdid(dd, b$y, tr, 2023)); r0 <- safe(sdid(dd[year <= 2022], b$y, tr, 2021))
      if (is.null(r1)) { fail("F13-F", test, b, "synthdid", "main", "synthdid failed or treated series incomplete"); next }
      note <- sprintf("synthdid, %s treated from 2023, donors = never-treated states (no Epoch campus >= 100 MW) with a complete series; placebo SE", tr)
      for (rl in c("main","leadrule-lag")) add("F13-F", test, b, "synthdid", rl, r1$est, r1$se, 2*pnorm(-abs(r1$est/r1$se)), r1$est - 1.96*r1$se, r1$est + 1.96*r1$se, r1$N, r1$ns, note, term="ATT", years=r1$yrs)
      if (is.null(r0)) fail("F13-F", test, b, "synthdid", "leadrule-lead", "in-time placebo failed") else
        add("F13-F", test, b, "synthdid", "leadrule-lead", r0$est, r0$se, 2*pnorm(-abs(r0$est/r0$se)), r0$est - 1.96*r0$se, r0$est + 1.96*r0$se, r0$N, r0$ns,
            "in-time placebo: fake treatment 2021 on data to 2022", term="ATT placebo", years=r0$yrs) } } }

# ======================= F3 CCE pooled =======================
if (PART == "F3") { suppressPackageStartupMessages(library(plm))
  for (bn in names(BASES)) { b <- BASES[[bn]]; test <- paste0("F3-ccep_", bn)
    cc <- function(x, dd) { pd <- pdata.frame(as.data.frame(dd[, .(state, year, yy=get(b$y), xx=get(x))]), index=c("state","year"))
      m <- pcce(yy ~ xx, data=pd, model="p"); ct <- summary(m)$CoefTable; df <- nrow(dd) - uniqueN(dd$state)
      c(ct["xx",1], ct["xx",2], ct["xx",4], ct["xx",1] - qt(.975, df)*ct["xx",2], ct["xx",1] + qt(.975, df)*ct["xx",2]) }
    d1 <- smp(bdat(b), c(b$y, b$x)); d2 <- smp(bdat(b), c(b$y, b$x, b$xf))
    note <- "plm::pcce pooled (CCEP), y on AI only; cross-section averages of y and AI absorb common factors; plm default nonparametric SE"
    for (sp in list(list("main", b$x, d1, note), list("leadrule-lag", b$x, d2, "lead-check sample"), list("leadrule-lead", b$xf, d2, "AI(t+1) in place of AI(t-1)"))) {
      r <- safe(cc(sp[[2]], sp[[3]])); if (is.null(r)) { fail("F13-F", test, b, "ccep", sp[[1]], "pcce failed"); next }
      add("F13-F", test, b, "ccep", sp[[1]], r[1], r[2], r[3], r[4], r[5], nrow(sp[[3]]), uniqueN(sp[[3]]$state), sp[[4]], term=sp[[2]]) } } }

# ======================= F4 negative-control adjustment =======================
if (PART == "F4") for (bn in names(BASES)) { b <- BASES[[bn]]; test <- paste0("F4-negctrl_", bn); nc <- c("lnPet_l1","lnDist_l1")
  d1 <- smp(bdat(b), c(b$y, b$x, b$ctl, nc)); m <- safe(ff(b$y, b$x, c(b$ctl, nc), d1))
  add_fx("F13-F", test, b, "main", m, b$x, d1, "ln pet-care (812910) and ln distillery (312140) jobs at t-1 added as controls")
  if (!is.null(m)) for (k in nc) { r <- lin(m, b$x, k)
    add("F13-F-negctrl-diff (display)", paste0(test, "_minus_", sub("_l1", "", k)), b, "ols", "display", r[1], r[2], r[3], r[4], r[5], nobs(m), uniqueN(d1$state),
        sprintf("beta_AI - beta_%s (lincom, clustered by state)", sub("_l1", "", k)), term=paste(b$x, "-", k)) }
  d2 <- smp(bdat(b), c(b$y, b$x, b$xf, b$ctl, nc))
  add_fx("F13-F", test, b, "leadrule-lag", safe(ff(b$y, b$x, c(b$ctl, nc), d2)), b$x, d2, "lead-check sample")
  add_fx("F13-F", test, b, "leadrule-lead", safe(ff(b$y, b$xf, c(b$ctl, nc), d2)), b$xf, d2, "AI(t+1) in place of AI(t-1)") }

# ======================= F5, F6 region-by-year effects =======================
if (PART == "F56") for (bn in names(BASES)) { b <- BASES[[bn]]
  for (g in list(list("F5-divyear", "state + division^year", "division", "census division x year FE"), list("F6-rtoyear", "state + iso^year", "iso", "RTO x year FE (none and SERC-other own groups)"))) {
    test <- paste0(g[[1]], "_", bn); d1 <- smp(bdat(b), c(b$y, b$x, b$ctl, g[[3]])); d2 <- smp(bdat(b), c(b$y, b$x, b$xf, b$ctl, g[[3]]))
    add_fx("F13-F", test, b, "main", safe(ff(b$y, b$x, b$ctl, d1, fe=g[[2]])), b$x, d1, g[[4]])
    add_fx("F13-F", test, b, "leadrule-lag", safe(ff(b$y, b$x, b$ctl, d2, fe=g[[2]])), b$x, d2, "lead-check sample")
    add_fx("F13-F", test, b, "leadrule-lead", safe(ff(b$y, b$xf, b$ctl, d2, fe=g[[2]])), b$xf, d2, "AI(t+1) in place of AI(t-1)") } }

# ======================= F7 HonestDiD =======================
if (PART == "F7") { suppressPackageStartupMessages(library(HonestDiD))
  hd <- function(beta, sig, npre, npost, lab, src) {
    l <- rep(1/npost, npost); oc <- constructOriginalCS(betahat=beta, sigma=sig, numPrePeriods=npre, numPostPeriods=npost, l_vec=l)
    rm <- createSensitivityResults_relativeMagnitudes(betahat=beta, sigma=sig, numPrePeriods=npre, numPostPeriods=npost, Mbarvec=c(0.5, 1), l_vec=l)
    rbind(data.table(source=src, event_study=lab, Mbar=0, ci_lo=as.numeric(oc$lb), ci_hi=as.numeric(oc$ub), method="original CI"),
          data.table(source=src, event_study=lab, Mbar=as.numeric(rm$Mbar), ci_lo=as.numeric(rm$lb), ci_hi=as.numeric(rm$ub), method=paste("relative magnitudes,", rm$method))) }
  HR <- list()
  for (t in c("pooled","solar","wind","battery")) { f <- file.path(OUT, sprintf("f13d_es_F13-D_%s_epri.rds", t)); if (!file.exists(f)) next
    e <- readRDS(f); o <- order(e$k); k <- e$k[o]; beta <- e$beta[o]; sig <- e$sigma[o, o]
    r <- safe(hd(beta, sig, sum(k < 2022), sum(k > 2022), paste0("F13-D epri ", t), "F13-D PPML event study, reference 2022"))
    HR[[length(HR)+1]] <- if (is.null(r)) data.table(source="F13-D", event_study=paste0("F13-D epri ", t), status="FAILED") else r[, status := "ok"] }
  for (f in list.files(OUT, "^f13e_cs_dynamic_.*\\.rds$", full.names=TRUE)) { dy <- readRDS(f)$dy; y <- sub("f13e_cs_dynamic_(.*)\\.rds", "\\1", basename(f))
    IF <- dy$inf.function$dynamic.inf.func.e; n <- nrow(IF); V <- crossprod(as.matrix(IF)) / n / n; e <- dy$egt; bt <- dy$att.egt
    keep <- e != -1; e <- e[keep]; bt <- bt[keep]; V <- V[keep, keep]
    r <- safe(hd(bt, V, sum(e < -1), sum(e >= 0), paste0("F13-E CS ", y), "F13-E Callaway-Sant'Anna dynamic, never-treated, universal base (e = -1 dropped)"))
    HR[[length(HR)+1]] <- if (is.null(r)) data.table(source="F13-E", event_study=paste0("F13-E CS ", y), status="FAILED") else r[, status := "ok"] }
  HR <- rbindlist(HR, fill=TRUE); HR[, `:=`(family="F13-F-honestdid (display)", excludes_zero=ci_lo > 0 | ci_hi < 0, note=paste(TAG, "average post-period effect; display, no BH"),
                                             method_tag=sprintf("f13_F7_honestdid_%s_Mbar%s", gsub(" ", "-", event_study), Mbar))]
  fwrite(HR, file.path(OUT, "f13f_F7.csv")); print(HR[, .(event_study, method, Mbar, ci_lo=signif(ci_lo, 3), ci_hi=signif(ci_hi, 3), excludes_zero, status)]); quit(save="no") }

# ======================= F8 local projections =======================
if (PART == "F8") for (bn in names(BASES)) { b <- BASES[[bn]]; dd <- copy(DAT[[b$d]]); setorder(dd, state, year)
  dd[, ylag := shift(get(b$y), 1), by=state]
  for (h in 0:5) { dd[, yh := shift(get(b$y), -h, type="shift") - ylag, by=state]; d1 <- smp(dd[year %between% b$yrs], c("yh", b$x0, b$cov))
    m <- safe(ff("yh", b$x0, b$cov, d1)); add_fx("F13-F-LP", sprintf("F8-lp-h%d_%s", h, bn), b, "main", m, b$x0, d1,
      sprintf("local projection: y(t+%d) - y(t-1) on AI(t) and controls at t; no lead rule (never a finding)", h)) } }

# ======================= F9 brms partial pooling =======================
if (PART == "F9") { suppressPackageStartupMessages(library(brms)); BR <- list()
  for (bn in names(BASES)) { b <- BASES[[bn]]; dd <- smp(bdat(b), c(b$y, b$x, b$ctl)); dd[, fyear := factor(year)]
    f <- bf(as.formula(sprintf("%s ~ %s + %s + fyear + (1 + %s | state)", b$y, b$x, paste(b$ctl, collapse=" + "), b$x)))
    m <- safe(brm(f, data=as.data.frame(dd), chains=4, iter=2000, cores=4, seed=499, refresh=0, silent=2))
    if (is.null(m)) { fail("F13-F-brms (display)", paste0("F9-brms_", bn), b, "brms", "display", "brm failed"); next }
    fx <- fixef(m)[b$x, ]; cs <- coef(m)$state[, , b$x]; ex <- rownames(cs)[cs[, "Q2.5"] > 0 | cs[, "Q97.5"] < 0]
    rh <- max(rhat(m), na.rm=TRUE); dv <- sum(subset(nuts_params(m), Parameter == "divergent__")$Value)
    add("F13-F-brms (display)", paste0("F9-brms_", bn), b, "brms", "display", fx["Estimate"], fx["Est.Error"], NA_real_, fx["Q2.5"], fx["Q97.5"], nrow(dd), uniqueN(dd$state),
        sprintf("population slope, 95%% posterior interval; brms default priors, 4 x 2000, seed 499; max Rhat %.3f; %d divergent; states whose own slope interval excludes 0: %s",
                rh, dv, if (length(ex)) paste(ex, collapse=" ") else "none"), term=b$x)
    BR[[length(BR)+1]] <- data.table(base=bn, state=rownames(cs), slope=cs[, "Estimate"], q025=cs[, "Q2.5"], q975=cs[, "Q97.5"], excludes_zero=rownames(cs) %in% ex) }
  fwrite(rbindlist(BR), file.path(OUT, "f13f_F9_state_slopes.csv")) }

# ======================= F10 alternative inference =======================
if (PART == "F10") { suppressPackageStartupMessages(library(fwildclusterboot))
  for (bn in names(BASES)) { b <- BASES[[bn]]; dd <- smp(bdat(b), c(b$y, b$x, b$ctl, "lat", "lon")); m <- safe(ff(b$y, b$x, b$ctl, dd))
    if (is.null(m)) { fail("F13-F-inference (display)", paste0("F10_", bn), b, "ols", "display", "base fit failed"); next }
    dqrng::dqset.seed(499); set.seed(499)
    # fwildclusterboot 0.14.3 errors on fixest 0.14.2 objects ("non-numeric argument to binary operator"); the identical model as lm with state and year dummies works (X13-4)
    ml <- lm(as.formula(paste(b$y, "~", paste(c(b$x, b$ctl), collapse=" + "), "+ factor(state) + factor(year)")), data=as.data.frame(dd))
    stopifnot(abs(coef(ml)[[b$x]] - coef(m)[[b$x]]) < 1e-8)
    w <- safe(boottest(ml, param=b$x, clustid="state", B=9999, type="webb"))
    if (is.null(w)) fail("F13-F-inference (display)", paste0("F10-wcb_", bn), b, "ols", "display", "boottest failed") else
      add("F13-F-inference (display)", paste0("F10-wcb_", bn), b, "ols", "display", coef(m)[[b$x]], NA_real_, pval(w), confint(w)[1], confint(w)[2], nobs(m), uniqueN(dd$state),
          "wild cluster bootstrap (fwildclusterboot::boottest, 9,999 draws, Webb weights, seed 499), clustered by state; run on the identical lm with state and year dummies (X13-4)", term=b$x)
    for (km in c(500, 1000)) { mc <- safe(ff(b$y, b$x, b$ctl, dd, vc=vcov_conley(lat="lat", lon="lon", cutoff=km)))
      add_fx("F13-F-inference (display)", sprintf("F10-conley%d_%s", km, bn), b, "display", mc, b$x, dd, sprintf("Conley SE, %d km cutoff (fixest vcov_conley, state land centroids)", km)) } } }

# ======================= collect =======================
if (PART == "collect") {
  parts <- c("base","F1","F2","F3","F4","F56","F8","F9","F10")
  miss <- parts[!file.exists(file.path(OUT, sprintf("f13f_%s.csv", parts)))]; if (length(miss)) stop("missing parts: ", paste(miss, collapse=", "))
  res <- rbindlist(lapply(parts, function(p) fread(file.path(OUT, sprintf("f13f_%s.csv", p)))), fill=TRUE)
  LAM <- fread(file.path(OUT, "f13h_attenuation.csv"))
  res[role=="main" & status=="ok" & family %in% c("F13-F","F13-F-LP"), qval := p.adjust(pval, "BH"), by=family]
  lr <- res[role %in% c("leadrule-lag","leadrule-lead") & status=="ok", .(family, test, ai, role, estimate, pval)]
  w <- dcast(lr, family + test + ai ~ role, value.var=c("estimate","pval"))
  w <- w[, .(family, test, ai, lag_same_sample=`estimate_leadrule-lag`, lead_est=`estimate_leadrule-lead`, lead_p=`pval_leadrule-lead`)]
  w[, lead_rule_pass := !is.na(lead_est) & abs(lead_est) < 0.5 * abs(lag_same_sample) & lead_p >= 0.10]
  res <- merge(res, w, by=c("family","test","ai"), all.x=TRUE)
  res[, mde := 2.8 * (ci_hi - ci_lo) / 3.92]
  res[, lambda10 := fifelse(estimator %in% c("fect-ife","synthdid"), NA_real_, fifelse(ai=="A1", LAM[ai=="A1", lambda_noise10], fifelse(ai=="jobs1000", LAM[ai=="A2", lambda_noise10], NA_real_)))]
  res[, mde_over_lambda := fifelse(!is.na(lambda10) & lambda10 > 0, mde / lambda10, NA_real_)]
  res[, finding := family=="F13-F" & role=="main" & status=="ok" & !is.na(qval) & qval < 0.10 & lead_rule_pass %in% TRUE]
  fwrite(res, file.path(OUT, "f13f_results.csv"))
  print(res[role %in% c("main","main-ref","display") & !grepl("negctrl", family), .(family, test, est=signif(estimate, 3), p=round(pval, 3), q=round(qval, 3), N, n_states,
                                                                     lead=signif(lead_est, 3), lead_p=round(lead_p, 3), pass=lead_rule_pass, finding, status)])
  print(res[, .N, by=status]); quit(save="no") }
save_part()
cat("done 13c part", PART, "\n")
