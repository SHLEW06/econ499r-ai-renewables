#!/usr/bin/env Rscript
# 12_finalize.R: prompt 12, Part 2 (EXPERIMENTS.md section 16.1-16.2). Every row is post hoc.
#   16.1  Fang column 6 on the June 2023 SEDS: without ln EPU; with each EPU series (state, national, composite).
#   16.2  Lagged-controls check: 11b primary (A5, A1; ALL-11b), Fang-bridge final spec (s6-noDC), H1 baseline (ctrl4).
# Output: results/<date>/finalize/. Usage: Rscript code/R/12_finalize.R --date YYYY-MM-DD
source("code/R/09_common.R")
date_arg <- parse_date()
OUT <- file.path("results", date_arg, "finalize"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
P11 <- "results/2026-11-26/fang_focus/tables/ff_analysis_panel_11b.csv"
need(c("data/fang_panel.csv", "data/seds_old_basis.csv", P11, "data/out/state_panel_2015_2025.csv"))
if (dir.exists("data/raw/bea_archive")) message("NOTE: data/raw/bea_archive exists; 16.1(c) is not coded in this driver.")

R <- list()
rec <- function(part, design, ai, y, version, mod, x, sample, note="", dat=NULL) {
  if (!is.null(dat)) sample <- sprintf("%ds%d_%d", uniqueN(dat$state), min(dat$year), max(dat$year))
  ct <- coeftable(mod); ci <- confint(mod)
  if (!(x %in% rownames(ct))) { R[[length(R)+1]] <<- data.table(tag=sprintf("fin_%s_%s_%s_%s_%s", part, design, ai, y, version), part=part, design=design,
                                  ai=ai, outcome=y, version=version, term=x, status="FAILED", note=paste(note, "term dropped")); return(invisible(NULL)) }
  fe <- fixef(mod); na <- if ("state" %in% names(fe)) length(fe$state) else NA_integer_
  R[[length(R)+1]] <<- data.table(tag=sprintf("fin_%s_%s_%s_%s_%s", part, design, ai, y, version), part=part, design=design, ai=ai, outcome=y, version=version,
    term=x, estimate=ct[x,1], se=ct[x,2], pval=ct[x,4], ci_lo=ci[x,1], ci_hi=ci[x,2], N=nobs(mod), n_areas=na, sample=sample, status="ok", note=paste("post hoc (12);", note))
  invisible(mod) }
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]
lagcols <- function(dd, v) { for (c in v) dd[, (paste0(c, "_cl1")) := shift(get(c), 1), by=state]; invisible(dd) }

# ============ 16.1 Fang column 6, June 2023 SEDS ============
d <- fread("data/fang_panel.csv"); sb <- fread("data/seds_old_basis.csv")
d <- merge(d, sb[, .(state, year, RETCB_arch2021)], by=c("state","year"), all.x=TRUE)[year %between% c(2018, 2021)]
d[, `:=`(lnET=log(re_bbtu), lnET_arch=log(RETCB_arch2021), lnAIp=log(ai_postings), lnEPU=log(epu_composite), lnEPUS=log(epu_state), lnEPUN=log(epu_national),
         lnEP=log(ep_tetcd), lnGDP=log(gdp_real_musd2017), lnPOP=log(population/1000), lnEDU=log(edu_bach_per1000))]
OTH <- c("lnEP","lnGDP","lnPOP","lnEDU")
V161 <- list(base=c("lnEPU", OTH), noEPU=OTH, EPUS=c("lnEPUS", OTH), EPUN=c("lnEPUN", OTH), EPUSN=c("lnEPUS","lnEPUN", OTH))
FANG <- 0.0531
for (sv in c("arch","cur")) { y <- if (sv=="arch") "lnET_arch" else "lnET"
  for (vn in names(V161)) { m <- feols(as.formula(paste(y, "~ lnAIp +", paste(V161[[vn]], collapse=" + "), "| state")), data=d, vcov="iid")
    rec("p21", paste0("fang6-", sv), "aipostings", y, vn, m, "lnAIp", "51s2018_2021", sprintf("Fang col. 6 controls: %s; state FE; iid SEs", paste(V161[[vn]], collapse=", "))) } }
F21 <- rbindlist(R); R <- list()
b0 <- F21[design=="fang6-arch" & version=="base", estimate]
F21[design=="fang6-arch", gap_closed_share := (estimate - b0) / (FANG - b0)]
F21[, `:=`(fang_published=FANG, base_june2023=b0)]
stopifnot(abs(round(b0, 4) - 0.0348) < 1e-4)
fwrite(F21, file.path(OUT, "part2_fang_col6_epu.csv"))
print(F21[, .(design, version, estimate=round(estimate,4), p=round(pval,3), N, gap_closed=round(gap_closed_share,3))])

# ============ 16.2 Lagged controls ============
lead_check <- function(design, ai, y, version, dd, xl, xf, ctl, sample) {
  ds <- smp(dd, c(y, xl, xf, ctl))
  ml <- feols(as.formula(paste(y, "~", paste(c(xl, ctl), collapse=" + "), "| state + year")), data=ds, vcov=~state)
  mf <- feols(as.formula(paste(y, "~", paste(c(xf, ctl), collapse=" + "), "| state + year")), data=ds, vcov=~state)
  rec("p22", design, ai, y, paste0(version, "-leadrule-lag"), ml, xl, sample, "AI(t-1) on the lead-check sample", ds)
  rec("p22", design, ai, y, paste0(version, "-leadrule-lead"), mf, xf, sample, "AI(t+1) in place of AI(t-1), same sample", ds) }
run3 <- function(design, ai, y, dd, x, xf, ctl, sample, gdp, ep) {
  lagc <- paste0(ctl, "_cl1"); d2 <- smp(dd, c(y, x, lagc))
  f <- function(cc, dat) feols(as.formula(paste(y, "~", paste(c(x, cc), collapse=" + "), "| state + year")), data=dat, vcov=~state)
  d1 <- smp(dd, c(y, x, ctl))
  rec("p22", design, ai, y, "i-asrun", f(ctl, d1), x, sample, "controls at t (as run)", d1)
  d2b <- smp(d2, ctl); rec("p22", design, ai, y, "i-asrun-lagsample", f(ctl, d2b), x, sample, "controls at t, on the lagged-controls sample", d2b)
  rec("p22", design, ai, y, "ii-lagged", f(lagc, d2), x, sample, "every control at t-1", d2)
  noc <- setdiff(ctl, c(gdp, ep)); d3 <- smp(dd, c(y, x, noc))
  rec("p22", design, ai, y, "iii-noGDPnoEP", f(noc, d3), x, sample, sprintf("without %s and %s", gdp, ep), d3)
  lead_check(design, ai, y, "ii-lagged", dd, x, xf, lagc, sample)
  lead_check(design, ai, y, "iii-noGDPnoEP", dd, x, xf, noc, sample) }

# (a) 11b primary, ALL-11b
D <- fread(P11); setorder(D, state, year)
CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU"); DRV <- c("rps_target","drv_solar_lcoe","drv_wind_lcoe","drv_solar_itc","drv_wind_ptc","drv_gas_hh")
ALL11 <- c(CF, DRV, "lnHDD","lnCDD","pdsi", "dc_incentive", "D7_retail_trend")
lagcols(D, ALL11); S <- D[year %between% c(2018, 2024)]
for (a in list(c("A5_epri","A5epri"), c("A1_lnpost","A1post"))) for (y in c("Y3_lnWS","Y1_lnET","Y5_lnGas"))
  run3("11b-ALL", a[2], y, S, paste0(a[1], "_l1"), paste0(a[1], "_f1"), ALL11, "2018-2024", "lnGDP", "lnEP")

# (b) Fang-bridge final spec (s6-noDC), current SEDS
fb <- fread("data/fang_panel.csv"); setorder(fb, state, year)
fb[, `:=`(lnET=log(re_bbtu), lnEPU=log(epu_composite), lnEP=log(ep_tetcd), lnGDP=log(gdp_real_musd2017), lnPOP=log(population/1000), lnEDU=log(edu_bach_per1000),
          lnAIp=log(ai_postings), lnAIj=log(dc_jobs))]
fb[, `:=`(lnAIp_l1=shift(lnAIp, 1), lnAIp_f1=shift(lnAIp, -1), lnAIj_f1=shift(lnAIj, -1)), by=state]; fb[, lnAIj_l1 := log(dc_jobs_lag1)]
lagcols(fb, CF)
run3("bridge-s6", "aipostings", "lnET", fb[year %between% c(2019, 2024) & is_dc==0], "lnAIp_l1", "lnAIp_f1", CF, "50s2019_2024", "lnGDP", "lnEP")
run3("bridge-s6", "dcjobs", "lnET", fb[year %between% c(2015, 2024) & is_dc==0], "lnAIj_l1", "lnAIj_f1", CF, "50s2015_2024", "lnGDP", "lnEP")

# (c) H1 baseline, ctrl4
H <- main_panel(); setorder(H, state, year); lagcols(H, CTRL4)
for (y in c("ln_ec","ln_ee","renew_share"))
  run3("h1-ctrl4", "ai518210", y, H, "ai_dc_per1000_lag1", "jobs_lead1", CTRL4, "50s2015_2025", "ln_gdp_pc", "price_c_kwh")

L22 <- rbindlist(R, fill=TRUE)
# BH within each block of 3 (design x AI x version) for the main rows; 2 for the bridge
main_v <- c("i-asrun","i-asrun-lagsample","ii-lagged","iii-noGDPnoEP")
L22[version %in% main_v & status=="ok", qval := p.adjust(pval, "BH"), by=.(design, ai, version)]
L22[design=="bridge-s6" & version %in% main_v & status=="ok", qval := p.adjust(pval, "BH"), by=.(design, version)]
# lead rule per (design, ai, outcome, version)
lr <- dcast(L22[grepl("leadrule", version)], design + ai + outcome + sub("-leadrule-.*", "", version) ~ sub(".*-leadrule-", "", version), value.var=c("estimate","pval"))
setnames(lr, 4, "version"); lr[, lead_rule_pass := abs(estimate_lead) < 0.5 * abs(estimate_lag) & pval_lead >= 0.10]
L22 <- merge(L22, lr[, .(design, ai, outcome, version, lead_est=estimate_lead, lead_p=pval_lead, lead_rule_pass)], by=c("design","ai","outcome","version"), all.x=TRUE)
L22[, changes_reading := version %in% c("ii-lagged","iii-noGDPnoEP") & !is.na(qval) & qval < 0.10 & lead_rule_pass %in% TRUE]
setorder(L22, design, ai, outcome, version)
fwrite(L22, file.path(OUT, "part2_lagged_controls.csv"))
print(L22[version %in% main_v, .(design, ai, outcome, version, est=signif(estimate,3), p=round(pval,3), q=round(qval,3), N, lead_ok=lead_rule_pass)])
cat("rows changing the reading:", sum(L22$changes_reading, na.rm=TRUE), "\n")
