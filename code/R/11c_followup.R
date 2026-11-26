#!/usr/bin/env Rscript
# 11c_followup.R: prompt 11b (EXPERIMENTS.md section 15.10, X10-X14). Every row here is post hoc.
# Inputs: results/2026-11-25/fang_focus/tables/ff_analysis_panel.csv (A6/A7 as built in 11b_fang_focus.R, X7 sign),
#         data/ff11b_{dc_incentive,rps_2000_2025,gen_2000_2025}.csv (econ499r_starter/scripts/build_fang_focus_11b.py).
# Output: results/<date>/fang_focus/tables/. Usage: Rscript code/R/11c_followup.R --date YYYY-MM-DD
source("code/R/09_common.R")
date_arg <- parse_date()
SRC <- "results/2026-11-25/fang_focus/tables/ff_analysis_panel.csv"
need(c(SRC, "data/ff11b_dc_incentive.csv", "data/ff11b_rps_2000_2025.csv", "data/ff11b_gen_2000_2025.csv"))
OUT <- file.path("results", date_arg, "fang_focus", "tables"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)

D <- fread(SRC)
D <- merge(D, fread("data/ff11b_dc_incentive.csv")[, .(state, year, dc_incentive)], by=c("state","year"), all.x=TRUE); setorder(D, state, year)
D[, `:=`(A5_epri_l1=shift(A5_epri, 1), A5_epri_f1=shift(A5_epri, -1)), by=state]
fwrite(D, file.path(OUT, "ff_analysis_panel_11b.csv"))

CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU")
DRV <- c("rps_target","drv_solar_lcoe","drv_wind_lcoe","drv_solar_itc","drv_wind_ptc","drv_gas_hh")
D3 <- c("lnHDD","lnCDD","pdsi"); D7 <- "D7_retail_trend"
SETS <- list(`ALL-11b`=c(CF, DRV, D3, "dc_incentive", D7), `ALL-11b-noD6`=c(CF, DRV, D3, D7), `ALL-11b-noD3D6`=c(CF, DRV, D7))
AIL <- list(A5=list(v="A5_epri", tag="A5epri"), A1=list(v="A1_lnpost", tag="A1post"), A7=list(v="A7_power", tag="A7power"))
PRIM <- list(P1="Y3_lnWS", P2="Y1_lnET", P3="Y5_lnGas")
S <- D[year %between% c(2018, 2024)]

R <- list()
fit <- function(y, x, dd, ctrl, fe="state + year", vc=~state)
  feols(as.formula(paste(y, "~", paste(c(x, ctrl), collapse=" + "), if (nzchar(fe)) paste("|", fe) else "")), data=dd, vcov=vc)
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]
rec <- function(block, spec, ai, y, mod, x, ctrlset, family=NA_character_, note="", term=x) {
  ct <- coeftable(mod); ci <- confint(mod)
  if (!(x %in% rownames(ct))) { R[[length(R)+1]] <<- data.table(tag=sprintf("ff11b_%s_%s_%s_%s_%s_%s", block, spec, ai, y, ctrlset, term), block=block, spec=spec, ai=ai,
                                outcome=y, term=term, ctrlset=ctrlset, family=family, status="FAILED", note=paste(note, "term dropped")); return(invisible(NULL)) }
  row <- data.table(tag=sprintf("ff11b_%s_%s_%s_%s_%s_%s", block, spec, ai, y, ctrlset, term), block=block, spec=spec, ai=ai, outcome=y, term=term, variable=x, ctrlset=ctrlset,
                    family=family, estimate=ct[x,1], se=ct[x,2], pval=ct[x,4], ci_lo=ci[x,1], ci_hi=ci[x,2], N=nobs(mod), n_areas=length(unique(fixef(mod)$state)),
                    years={ yy <- tryCatch(as.integer(names(fixef(mod)$year)), error=function(e) NA_integer_); if (length(yy) && !all(is.na(yy))) paste(range(yy), collapse="-") else NA_character_ }, status="ok", note=paste("post hoc (11b);", note))
  R[[length(R)+1]] <<- row; invisible(row) }
`%||%` <- function(a, b) if (is.null(a)) b else a
lincomb <- function(mod, vars) { b <- coef(mod)[vars]; V <- vcov(mod)[vars, vars]; e <- sum(b); se <- sqrt(sum(V)); df <- degrees_freedom(mod, "t")
  c(est=e, se=se, p=2*pt(-abs(e/se), df), lo=e-qt(.975, df)*se, hi=e+qt(.975, df)*se) }

# ================= X10/X11: P1-P3 with A5 (post-hoc fix), A1 and A7 under the 11b control sets =================
for (an in names(AIL)) { a <- AIL[[an]]; x1 <- paste0(a$v, "_l1"); xf <- paste0(a$v, "_f1")
  for (pn in names(PRIM)) { y <- PRIM[[pn]]
    for (cs in names(SETS)) { ctl <- SETS[[cs]]; fam <- if (an=="A5" && cs=="ALL-11b") "primary-A5" else NA_character_
      da <- smp(S, c(y, x1, ctl)); m <- fit(y, x1, da, ctl)
      rec("E11b", paste0(pn, "-a"), a$tag, y, m, x1, cs, fam, if (an=="A5") "post-hoc fix: A5 in place of A7" else "")
      rec("E11b", paste0(pn, "-b-fang-sameSample"), a$tag, y, fit(y, x1, da, CF), x1, paste0("CF@", cs), NA_character_, "Fang controls on this sample")
      ds <- smp(S, c(y, x1, xf, ctl))
      rec("E11b", paste0(pn, "-leadrule-lag"), a$tag, y, fit(y, x1, ds, ctl), x1, cs, NA_character_, "AI(t-1) on the lead-check sample")
      rec("E11b", paste0(pn, "-leadrule-lead"), a$tag, y, fit(y, xf, ds, ctl), xf, cs, NA_character_, "AI(t+1) in place of AI(t-1), same sample") }
    db <- smp(S, c(y, x1, CF)); rec("E11b", paste0(pn, "-b-fang"), a$tag, y, fit(y, x1, db, CF), x1, "CF", NA_character_, "Fang controls, full sample")
    noep <- setdiff(SETS[["ALL-11b"]], "lnEP"); dc <- smp(S, c(y, x1, noep)); rec("E11b", paste0(pn, "-c-noEP"), a$tag, y, fit(y, x1, dc, noep), x1, "ALL-11b-noEP", NA_character_, "no energy price")
    if (y != "Y1_lnET") { ctl <- setdiff(SETS[["ALL-11b-noD3D6"]], c("lnEP","lnEDU")); S25 <- D[year %between% c(2018, 2025)]; de <- smp(S25, c(y, x1, ctl))
      rec("E11b", paste0(pn, "-c-noEP-noEDU-to2025"), a$tag, y, fit(y, x1, de, ctl), x1, "ALL-11b-noD3D6-noEP-noEDU", NA_character_, "adds 2025 (the second A5 year)") } } }
# A5 coverage note: which years carry nonzero A5(t-1)
fwrite(S[!is.na(A5_epri_l1), .(n_areas=uniqueN(state), nonzero=sum(A5_epri_l1 > 0)), by=year], file.path(OUT, "x10_A5_lag_coverage.csv"))

# ================= X12: leave-one-state-out (A5 and A1) =================
LOO <- list()
for (cs in c("ALL-11b-noD6","ALL-11b")) for (an in c("A5","A1")) { a <- AIL[[an]]; x1 <- paste0(a$v, "_l1"); ctl <- SETS[[cs]]
  for (pn in names(PRIM)) { y <- PRIM[[pn]]; da <- smp(S, c(y, x1, ctl)); f0 <- fit(y, x1, da, ctl); b0 <- coef(f0)[[x1]]; se0 <- se(f0)[[x1]]
    for (s in sort(unique(da$state))) { m <- tryCatch(fit(y, x1, da[state != s], ctl), error=function(e) NULL)
      b <- if (!is.null(m) && x1 %in% names(coef(m))) coef(m)[[x1]] else NA_real_
      LOO[[length(LOO)+1]] <- data.table(ctrlset=cs, ai=a$tag, test=pn, outcome=y, dropped=s, beta_drop=b, beta_full=b0, se_full=se0, N_full=nobs(f0),
                                         moves_gt_1se=!is.na(b) && abs(b - b0) > se0) } } }
LOO <- rbindlist(LOO); fwrite(LOO, file.path(OUT, "x12_leave_one_state_out.csv"))

# ================= X13: RPS positive control, 2005-2025 =================
G <- merge(fread("data/ff11b_gen_2000_2025.csv"), fread("data/ff11b_rps_2000_2025.csv")[, .(state, year, rps_target)], by=c("state","year")); setorder(G, state, year)
for (k in 1:5) G[, (paste0("rps_l", k)) := shift(rps_target, k), by=state]
G[, `:=`(ln_wind=log(fifelse(gen_wind_mwh > 0, gen_wind_mwh, NA_real_)), ln_ws=log(fifelse(gen_wind_mwh + gen_solar_mwh > 0, gen_wind_mwh + gen_solar_mwh, NA_real_)),
         ln_solar=log(fifelse(gen_solar_mwh > 0, gen_solar_mwh, NA_real_)))]
RL <- c("rps_target", paste0("rps_l", 1:5)); PC <- list()
for (y in c("ln_wind","ln_ws","ln_solar")) { dd <- smp(G[year %between% c(2005, 2025)], c(y, RL)); m <- fit(y, RL, dd, character(0))
  fam <- if (y != "ln_solar") "poscontrol-2005" else NA_character_
  s05 <- lincomb(m, RL); s35 <- lincomb(m, RL[4:6])
  R[[length(R)+1]] <- data.table(tag=sprintf("ff11b_X13_rpslags_%s_sum0-5", y), block="X13", spec="rps-lags0-5-sum", ai="rps", outcome=y, term="sum_l0_l5", ctrlset="none", family=fam,
                                 estimate=s05[["est"]], se=s05[["se"]], pval=s05[["p"]], ci_lo=s05[["lo"]], ci_hi=s05[["hi"]], N=nobs(m), n_areas=uniqueN(dd$state),
                                 years=paste(range(dd$year), collapse="-"), status="ok", note=if (y=="ln_solar") "post hoc (11b); solar-only, comparison with DMM (RPS raises wind, not solar)" else "post hoc (11b)")
  R[[length(R)+1]] <- data.table(tag=sprintf("ff11b_X13_rpslags_%s_sum3-5", y), block="X13", spec="rps-lags3-5-sum", ai="rps", outcome=y, term="sum_l3_l5", ctrlset="none", family=NA_character_,
                                 estimate=s35[["est"]], se=s35[["se"]], pval=s35[["p"]], ci_lo=s35[["lo"]], ci_hi=s35[["hi"]], N=nobs(m), n_areas=uniqueN(dd$state),
                                 years=paste(range(dd$year), collapse="-"), status="ok", note="post hoc (11b); delayed part (lags 3-5)")
  ct <- coeftable(m); ci <- confint(m)
  PC[[y]] <- data.table(outcome=y, lag=0:5, estimate=ct[RL,1], se=ct[RL,2], pval=ct[RL,4], ci_lo=ci[RL,1], ci_hi=ci[RL,2], N=nobs(m), n_areas=uniqueN(dd$state), years=paste(range(dd$year), collapse="-")) }
fwrite(rbindlist(PC), file.path(OUT, "x13_rps_lags_2005_2025.csv"))

# ================= X14: rows that use D6, rerun with dc_incentive (A7 as registered; A5 added) =================
ALL <- SETS[["ALL-11b"]]
for (pn in names(PRIM)) { y <- PRIM[[pn]]
  for (an in c("A7","A5")) { x1 <- paste0(AIL[[an]]$v, "_l1"); da <- smp(S, c(y, x1, ALL)); da[, t := year - 2018]
    rec("G1-11b", paste0(pn, "-statetrends"), AIL[[an]]$tag, y, fit(y, x1, da, ALL, "state[t] + year"), x1, "ALL-11b", NA_character_, "all controls (11b) + state linear trends") }
  for (pl in list(c("petcare","lnPet_l1"), c("distillery","lnDist_l1"))) { dd <- smp(S, c(y, pl[2], ALL))
    rec("G2-11b", paste0(pn, "-placebo"), pl[1], y, fit(y, pl[2], dd, ALL), pl[2], "ALL-11b", NA_character_, "ln industry employment (t-1) in place of AI") } }
OS <- list()
for (pn in c("P1","P2")) for (an in c("A7","A5")) { y <- PRIM[[pn]]; x <- paste0(AIL[[an]]$v, "_l1"); da <- smp(S, c(y, x, ALL))
  ro <- fit(y, x, da, CF); rf <- fit(y, x, da, ALL); b0 <- coef(ro)[[x]]; bt <- coef(rf)[[x]]
  R0 <- as.numeric(fitstat(ro, "wr2")); Rt <- as.numeric(fitstat(rf, "wr2")); Rmax <- min(1.3 * Rt, 1)
  dm <- demean(as.matrix(da[, c(y, x), with=FALSE]), da[, .(state, year)]); sy2 <- var(dm[, 1]); sx2 <- var(dm[, 2])
  Zr <- demean(as.matrix(da[, ..CF]), da[, .(state, year)]); tx <- var(resid(lm(dm[, 2] ~ Zr))); bb <- 0
  num <- (bt - bb) * (Rt - R0) * sy2 * tx + (bt - bb) * sx2 * tx * (b0 - bt)^2 + 2 * (bt - bb)^2 * (tx * (b0 - bt) * sx2) + (bt - bb)^3 * (tx * sx2 - tx^2)
  den <- (Rmax - Rt) * sy2 * (b0 - bt) * sx2 + (bt - bb) * (Rmax - Rt) * sy2 * (sx2 - tx) + (bt - bb)^2 * (tx * (b0 - bt) * sx2) + (bt - bb)^3 * (tx * sx2 - tx^2)
  OS[[length(OS)+1]] <- data.table(test=pn, ai=AIL[[an]]$tag, outcome=y, beta_restricted=b0, R2_restricted_within=R0, beta_full=bt, R2_full_within=Rt, R_max=Rmax,
                                   delta_for_beta0=num/den, beta_star_delta1_approx=bt - (b0 - bt) * (Rmax - Rt) / (Rt - R0), N=nobs(rf), note="post hoc (11b); full = ALL-11b") }
fwrite(rbindlist(OS), file.path(OUT, "g4_oster_11b.csv"))
GA <- list(); rr <- rbindlist(R, fill=TRUE)
for (pn in c("P1","P2")) for (an in c("A7","A5")) { y <- PRIM[[pn]]; x <- paste0(AIL[[an]]$v, "_l1"); r <- rr[block=="E11b" & spec==paste0(pn, "-a") & ai==AIL[[an]]$tag & ctrlset=="ALL-11b"]
  a0 <- D[state=="GA" & year==2018, get(x)]; a1 <- D[state=="GA" & year==2024, get(x)]; dY <- D[state=="GA" & year==2024, get(y)] - D[state=="GA" & year==2018, get(y)]
  if (nrow(r)) GA[[length(GA)+1]] <- data.table(test=pn, ai=AIL[[an]]$tag, outcome=y, coef=r$estimate, coef_lo=r$ci_lo, coef_hi=r$ci_hi, ga_change_ai_lag=a1 - a0, implied_change=r$estimate*(a1 - a0),
                                                implied_lo=min(r$ci_lo*(a1 - a0), r$ci_hi*(a1 - a0)), implied_hi=max(r$ci_lo*(a1 - a0), r$ci_hi*(a1 - a0)), actual_change_2018_2024=dY,
                                                ga_in_sample=nrow(r) > 0, note="post hoc (11b); log points; not a forecast") }
fwrite(rbindlist(GA), file.path(OUT, "h_georgia_11b.csv"))
# F7 event study with dc_incentive (low-confidence states missing)
EV <- D[!is.na(dc_incentive)]; EV[, adopt := { z <- year[dc_incentive == 1]; if (length(z) && min(z) >= 2016) min(z) else NA_real_ }, by=state]
EV[, ev := pmin(pmax(year - adopt, -3), 3)]; for (k in c(-3, -2, 0, 1, 2, 3)) EV[, (sprintf("ev_%s", sub("-", "m", k))) := as.integer(!is.na(ev) & ev == k)]
EVV <- c("ev_m3","ev_m2","ev_0","ev_1","ev_2","ev_3"); ES <- list()
for (y in c("A2_lnjobs","A3_lncom")) { dd <- smp(EV, y); m <- fit(y, EVV, dd, character(0)); wp <- wald(m, keep="^ev_[0-3]$", print=FALSE); wpre <- wald(m, keep="^ev_m", print=FALSE)
  ct <- coeftable(m); ci <- confint(m)
  ES[[y]] <- data.table(outcome=y, term=rownames(ct), estimate=ct[,1], se=ct[,2], pval=ct[,4], ci_lo=ci[,1], ci_hi=ci[,2], N=nobs(m), n_areas=uniqueN(dd$state), adopters=uniqueN(EV[!is.na(adopt)]$state),
                        post_F=wp$stat, post_p=wp$p, pre_F=wpre$stat, pre_p=wpre$p) }
fwrite(rbindlist(ES), file.path(OUT, "f7_event_study_11b.csv"))

# ================= BH, write =================
res <- rbindlist(R, fill=TRUE); res[, qval := NA_real_]
for (f in unique(na.omit(res$family))) { i <- which(res$family==f & res$status=="ok"); res[i, qval := p.adjust(pval, "BH")] }
stopifnot(!anyDuplicated(res$tag)); fwrite(res, file.path(OUT, "ff11b_results.csv"))
print(res[block=="E11b" & grepl("-a$|b-fang$", spec), .(spec, ai, ctrlset, est=signif(estimate,3), p=round(pval,3), q=round(qval,3), N, n_areas, years)])
print(res[block=="X13", .(outcome, term, est=signif(estimate,3), p=round(pval,4), q=round(qval,3), N, n_areas, years)])
print(LOO[moves_gt_1se==TRUE, .(ctrlset, ai, test, dropped, beta_drop=round(beta_drop,3), beta_full=round(beta_full,3), se_full=round(se_full,3))])
cat("DONE\n")
