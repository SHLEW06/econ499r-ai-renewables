#!/usr/bin/env Rscript
# 13d_wooldridge.R: prompt 13, family F13-H (EXPERIMENTS.md 17.2). Every row post hoc (13).
#   Gate (STOP POINT B): B0 rows 22 and 26 and the audit's attenuation shares, to 3 decimals. Stops on a mismatch.
#   H1 attenuation table (Wooldridge eq. 9.36) for A1, A2, A2a, A2b, A2c, A5, A7.
#   H2 quantile regression on yearly changes, tau 0.25/0.50/0.75, A1 and A2, state-cluster bootstrap (999, seed 499); lead on the same sample.
# Output: results/<date>/final_tests/. Usage: Rscript code/R/13d_wooldridge.R --date YYYY-MM-DD [--stage gate|all]
source("code/R/09_common.R")
suppressPackageStartupMessages(library(quantreg))
date_arg <- parse_date()
args <- commandArgs(trailingOnly=TRUE); STAGE <- if ("--stage" %in% args) args[which(args=="--stage")+1] else "all"
OUT <- file.path("results", date_arg, "final_tests"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
P11 <- "results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv"
need(c(P11, "data/f13_jobs_variants.csv", "data/audit_2026-12-02/wooldridge/wooldridge_attenuation.csv"))
TAG <- "post hoc (13)"
CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU")

D <- fread(P11); J <- fread("data/f13_jobs_variants.csv")[, .(state, year, A2a, A2b, A2c, dc_break22)]
D <- merge(D, J, by=c("state","year"), all.x=TRUE); setorder(D, state, year)
lagv <- function(dd, v) { dd[, (paste0(v, "_l1")) := shift(get(v), 1), by=state]; dd[, (paste0(v, "_f1")) := shift(get(v), -1), by=state]; invisible(dd) }
for (v in c("A2a","A2b","A2c")) lagv(D, v)
# A2 unadjusted lag/lead exist as A2_lnjobs_l1/_f1; A1, A5, A7 likewise
AI <- list(A1=list(l="A1_lnpost_l1", f="A1_lnpost_f1"), A2=list(l="A2_lnjobs_l1", f="A2_lnjobs_f1"), A2a=list(l="A2a_l1", f="A2a_f1"),
           A2b=list(l="A2b_l1", f="A2b_f1"), A2c=list(l="A2c_l1", f="A2c_f1"), A5=list(l="A5_epri_l1", f="A5_epri_f1"), A7=list(l="A7_power_l1", f="A7_power_f1"))
S <- D[year %between% c(2018, 2024)]
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]
ci_of <- function(m, x) confint(m)[x, ]

# ---------------- Gate: B0 baseline ----------------
b0 <- function(a, y="Y1_lnET") { x <- AI[[a]]$l; d0 <- smp(S, c(y, x, CF))
  m <- feols(as.formula(paste(y, "~", x, "+", paste(CF, collapse=" + "), "| state + year")), data=d0, vcov=~state); list(m=m, d=d0, x=x) }
B <- list(); for (a in c("A1","A2")) for (y in c("Y1_lnET","Y3_lnWS")) { r <- b0(a, y); ci <- ci_of(r$m, r$x)
  B[[length(B)+1]] <- data.table(method=sprintf("f13_H_B0_%s_%s_CF_twfe_cl-state", a, y), family="F13-H-B0 (display)", ai=a, outcome=y, estimate=coef(r$m)[[r$x]],
    se=se(r$m)[[r$x]], pval=pvalue(r$m)[[r$x]], ci_lo=ci[1], ci_hi=ci[2], N=nobs(r$m), n_states=uniqueN(r$d$state), status="ok", note=paste(TAG, "audit B0 baseline re-run in R")) }
B <- rbindlist(B); print(B[, .(ai, outcome, est=round(estimate,4), p=round(pval,3), N)])

# ---------------- H1 attenuation ----------------
att <- function(a) { r <- b0(a); d0 <- r$d; x <- r$x
  w <- resid(feols(as.formula(paste(x, "~ 1 | state")), d0)); rs <- resid(feols(as.formula(paste(x, "~", paste(CF, collapse=" + "), "| state + year")), d0))
  # population variances (ddof 0), as numpy's default in the audit's Python
  vw <- mean((w - mean(w))^2); vr <- mean((rs - mean(rs))^2)
  lam <- function(p) max(0, 1 - p * vw / vr)
  out <- data.table(ai=a, N=nrow(d0), n_states=uniqueN(d0$state), within_var=vw, rstar_var=vr, rstar_share_of_within=vr/vw,
                    lambda_noise10=lam(.10), lambda_noise25=lam(.25), lambda_noise50=lam(.50), noise_2022_step_var=NA_real_, lambda_2022_step_only=NA_real_)
  if (a == "A2") { # measured NAICS-2022 step: state excess jump, present from AI year 2022 on (t = 2023, 2024 in the outcome window)
    d0[, step := fifelse(year - 1 >= 2022, dc_break22, 0)]; d0[is.na(step), step := 0]
    # X13-2: persistent step from AI year 2022, net of state and year FE
    st <- resid(feols(step ~ 1 | state + year, d0)); vs <- mean((st - mean(st))^2)
    out[, `:=`(noise_2022_step_var=vs, lambda_2022_step_only=max(0, 1 - vs / vr))] }
  out }
H1 <- rbindlist(lapply(names(AI), att))
H1[, `:=`(method=sprintf("f13_H1_attenuation_%s_Y1sample_CF_twfe", ai), family="F13-H1 (display, no BH)", status="ok", note=paste(TAG, "Wooldridge eq. 9.36; population variances"))]
print(H1[, .(ai, N, share=round(rstar_share_of_within,3), l10=round(lambda_noise10,3), l25=round(lambda_noise25,3), step=round(lambda_2022_step_only,3))])

# ---------------- Gate check ----------------
au <- fread("data/audit_2026-12-02/wooldridge/wooldridge_attenuation.csv")
G <- data.table(check=c("row22 A1 est","row22 A1 p","row22 A1 N","row26 A2 est","row26 A2 p","row26 A2 N","A1 rstar share","A2 rstar share","A2 lambda10","A2 NAICS-step lambda"),
  expected=c(-0.0496, 0.094, 306, -0.0259, 0.664, 357, round(au[ai=="A1_lnpost", rstar_share_of_within],3), round(au[ai=="A2_lnjobs", rstar_share_of_within],3),
             round(au[ai=="A2_lnjobs", lambda_noise10],3), round(au[ai=="A2_lnjobs", lambda_2022_step_only],3)),
  observed=c(B[ai=="A1" & outcome=="Y1_lnET", c(round(estimate,4), round(pval,3), N)], B[ai=="A2" & outcome=="Y1_lnET", c(round(estimate,4), round(pval,3), N)],
             round(H1[ai=="A1", rstar_share_of_within],3), round(H1[ai=="A2", rstar_share_of_within],3), round(H1[ai=="A2", lambda_noise10],3), round(H1[ai=="A2", lambda_2022_step_only],3)))
G[, match := abs(expected - observed) < 1e-9 | (check %like% "est" & abs(expected - observed) < 5e-4)]
G[, stop_item := check != "A2 NAICS-step lambda"]  # run sheet STOP POINT B covers rows 22/26 and the two shares; the step lambda is information only (X13-2)
G[, method := "f13_H_gate"]; print(G)
fwrite(G, file.path(OUT, "f13h_gate.csv")); fwrite(B, file.path(OUT, "f13h_b0_baseline.csv")); fwrite(H1, file.path(OUT, "f13h_attenuation.csv"))
if (!all(G[stop_item==TRUE]$match)) { cat("STOP POINT B: F13-H gate FAILED\n"); quit(status=3) }
cat("STOP POINT B: gate passed\n")
if (STAGE == "gate") quit(status=0)

# ---------------- H2 quantile regression on yearly changes ----------------
DD <- copy(D); setorder(DD, state, year)
dif <- function(v) DD[, (paste0("d_", v)) := get(v) - shift(get(v), 1), by=state]
for (v in c("Y3_lnWS", CF, "A1_lnpost_l1", "A1_lnpost_f1", "A2_lnjobs_l1", "A2_lnjobs_f1")) dif(v)
DS <- DD[year %between% c(2018, 2024)]
dCF <- paste0("d_", CF)
qfit <- function(d0, x, tau) rq(as.formula(paste("d_Y3_lnWS ~", x, "+", paste(dCF, collapse=" + "), "+ factor(year)")), tau=tau, data=d0, method="br")
boot_q <- function(d0, x, tau, B=999, seed=499) { set.seed(seed); sts <- unique(d0$state); bs <- rep(NA_real_, B); nc <- 0L
  for (b in seq_len(B)) { dr <- sample(sts, length(sts), replace=TRUE)
    db <- rbindlist(lapply(seq_along(dr), function(i) d0[state==dr[i]][, sid := i]))
    f <- tryCatch(suppressWarnings(qfit(db, x, tau)), error=function(e) NULL)
    if (is.null(f) || !(x %in% names(coef(f))) || !is.finite(coef(f)[[x]])) { nc <- nc + 1L; next }
    bs[b] <- coef(f)[[x]] }
  list(b=bs, nc=nc) }
Q <- list()
for (a in c("A1","A2")) { xl <- paste0("d_", AI[[a]]$l); xf <- paste0("d_", AI[[a]]$f)
  dl <- smp(DS, c("d_Y3_lnWS", xl, dCF)); dlf <- smp(DS, c("d_Y3_lnWS", xl, xf, dCF))
  for (tau in c(0.25, 0.50, 0.75)) {
    for (sp in list(list(n="lag", d=dl, x=xl), list(n="leadrule-lag", d=dlf, x=xl), list(n="leadrule-lead", d=dlf, x=xf))) {
      f <- qfit(sp$d, sp$x, tau); bt <- boot_q(sp$d, sp$x, tau); bb <- bt$b[is.finite(bt$b)]; sdb <- sd(bb); est <- coef(f)[[sp$x]]
      Q[[length(Q)+1]] <- data.table(method=sprintf("f13_H2_qreg_tau%.2f_%s_dY3lnWS_dCF_yeardummies_%s_boot999-state", tau, a, sp$n), family=if (sp$n=="lag") "F13-H2" else NA_character_,
        ai=a, tau=tau, spec=sp$n, term=sp$x, estimate=est, se=sdb, pval=2*pnorm(-abs(est/sdb)), ci_lo=quantile(bb, .025), ci_hi=quantile(bb, .975), N=nrow(sp$d),
        n_states=uniqueN(sp$d$state), boot_draws=999L, boot_nonconverged=bt$nc, status="ok",
        note=paste(TAG, if (a=="A1" && tau==0.25) "seen in the audit before registration (audit -0.087 [-0.176, -0.007]); cannot confirm itself" else "")) } } }
Q <- rbindlist(Q)
Q[family=="F13-H2", qval := p.adjust(pval, "BH")]
lr <- dcast(Q[spec!="lag"], ai + tau ~ spec, value.var=c("estimate","pval"))
setnames(lr, c("ai","tau","lag_same","lead","lag_same_p","lead_p"))
lr[, lead_rule_pass := abs(lead) < 0.5 * abs(lag_same) & lead_p >= 0.10]
Q <- merge(Q, lr[, .(ai, tau, lag_same_sample=lag_same, lead_est=lead, lead_p, lead_rule_pass)], by=c("ai","tau"), all.x=TRUE)
Q[, finding := family %in% "F13-H2" & qval < 0.10 & lead_rule_pass %in% TRUE]
Q[ai=="A1" & tau==0.25, finding := FALSE]  # seen before registration: cannot count as confirmation of itself
Q[, mde := 2.8 * (ci_hi - ci_lo) / 3.92]
fwrite(Q, file.path(OUT, "f13h_quantile.csv"))
print(Q[spec=="lag", .(ai, tau, est=round(estimate,4), lo=round(ci_lo,3), hi=round(ci_hi,3), p=round(pval,3), q=round(qval,3), N, lead=round(lead_est,3), lead_p=round(lead_p,3), pass=lead_rule_pass, nc=boot_nonconverged)])
cat("done 13d\n")
