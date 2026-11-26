#!/usr/bin/env Rscript
# 11b_fang_focus.R: prompts/11_fang_focus.md Parts A, C (indices, validation), E, F, G1, G2, G4, H (EXPERIMENTS.md section 15).
# Input data/ff_panel.csv (econ499r_starter/scripts/build_fang_focus_tables.py) and data/ff_validation_2023.csv.
# Output results/<date>/fang_focus/tables/. G3 (DML) runs in code/python/11_dml.py on the analysis panel written here.
# Usage: Rscript code/R/11b_fang_focus.R --date YYYY-MM-DD
source("code/R/09_common.R")
date_arg <- parse_date()
need(c("data/ff_panel.csv", "data/ff_validation_2023.csv", sprintf("data/raw/bls/placebo/qcew_%d_%s.csv", rep(2014:2024, 2), rep(c("312140","812910"), each=11))))
OUT <- file.path("results", date_arg, "fang_focus", "tables"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)

# ======================= data =======================
D <- fread("data/ff_panel.csv"); setorder(D, state, year)
D[, `:=`(lnEPU=log(epu_composite), lnEP=log(ep_tetcd), lnGDP=log(gdp_real_musd2017), lnPOP=log(population/1000), lnEDU=log(edu_bach_per1000), trend=year-2018)]
# placebo industries (QCEW state rows, private; zero or missing = missing, as 09)
fp <- data.table(fips=sprintf("%02d", c(1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,49,50,51,53,54,55,56)),
                 state=c("AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"))
q <- rbindlist(lapply(c("312140","812910"), function(c) rbindlist(lapply(2014:2024, function(y) {
  x <- fread(sprintf("data/raw/bls/placebo/qcew_%d_%s.csv", y, c), colClasses=list(character="area_fips"))
  x[agglvl_code==58 & own_code==5 & grepl("000$", area_fips) & area_fips!="US000", .(fips=substr(area_fips,1,2), year=y, naics=c, emp=annual_avg_emplvl)] }))))
q <- merge(q, fp, by="fips")[, emp := fifelse(emp > 0, emp, NA_real_)]
q <- dcast(q, state + year ~ naics, value.var="emp"); setnames(q, c("312140","812910"), c("emp_distill","emp_petcare")); setorder(q, state, year)
q[, `:=`(lnDist_l1=shift(log(emp_distill)), lnPet_l1=shift(log(emp_petcare))), by=state]
D <- merge(D, q[, .(state, year, lnDist_l1, lnPet_l1)], by=c("state","year"), all.x=TRUE); setorder(D, state, year)

# ---- A6 and A7: first principal component of pooled z-scores ----
LOAD <- list()
pc1 <- function(vars, lab, anchor) {
  ok <- complete.cases(D[, ..vars]); Z <- scale(as.matrix(D[ok, ..vars])); p <- prcomp(Z, center=FALSE, scale.=FALSE)
  # X7 (EXPERIMENTS 15.9): sign set so the loadings sum to a positive number (registered rule used `anchor`; kept as an argument for the record)
  s <- sign(sum(p$rotation[, 1])); sc <- rep(NA_real_, nrow(D)); sc[ok] <- s * p$x[, 1]
  LOAD[[lab]] <<- data.table(index=lab, component=vars, loading=s * p$rotation[, 1], var_share_pc1=summary(p)$importance[2, 1], N=sum(ok),
                             years=paste(range(D$year[ok]), collapse="-"))
  sc }
D[, A6_tool := pc1(c("A1_lnpost","post_per1000"), "A6_tool", "A1_lnpost")]
D[, A7_power := pc1(c("ai_dc_per1000","com_pc","A4_comres"), "A7_power", "ai_dc_per1000")]
fwrite(rbindlist(LOAD), file.path(OUT, "c_index_loadings.csv"))
# lags and leads
AIV <- c("A1_lnpost","A2_lnjobs","A3_lncom","A4_comres","A6_tool","A7_power","battery_per1000","add_solar_per1000","rps_target")
for (v in AIV) D[, (paste0(v, c("_l1","_l2","_l3","_f1","_f2"))) := list(shift(get(v), 1), shift(get(v), 2), shift(get(v), 3), shift(get(v), -1), shift(get(v), -2)), by=state]
D[, ln_wind := log(fifelse(gen_wind_mwh > 0, gen_wind_mwh, NA_real_))]
hi18 <- D[year==2018, .(state, hi_re18 = as.integer(renew_share > median(renew_share)))]
D <- merge(D, hi18, by="state"); D[, caer := as.integer(state %in% c("CA","TX"))]; setorder(D, state, year)
fwrite(D, file.path(OUT, "ff_analysis_panel.csv"))

CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU"); CFnoEDU <- setdiff(CF, "lnEDU")
DRV <- c("rps_target","drv_solar_lcoe","drv_wind_lcoe","drv_solar_itc","drv_wind_ptc","drv_gas_hh")
DNEW <- c("lnHDD","lnCDD","pdsi","lnGasP","D6_taxbreak","D7_retail_trend")
ALL <- c(CF, DRV, DNEW)
AIL <- list(A1=list(v="A1_lnpost", tag="A1post"), A2=list(v="A2_lnjobs", tag="A2jobs"), A7=list(v="A7_power", tag="A7power"), A6=list(v="A6_tool", tag="A6tool"))
YL <- c(Y1="Y1_lnET", Y2="Y2_lnWSG", Y3="Y3_lnWS", Y4="Y4_renew_share", Y5="Y5_lnGas")

# ======================= helpers =======================
R <- new.env(); R$r <- list()
fit <- function(y, x, dd, ctrl, fe="state + year", vc=~state)
  feols(as.formula(paste(y, "~", paste(c(x, ctrl), collapse=" + "), if (nzchar(fe)) paste("|", fe) else "")), data=dd, vcov=vc)
smp <- function(dd, v) dd[complete.cases(dd[, ..v])]
rec <- function(block, spec, ai, y, mod, x, ctrlset, family=NA_character_, note="", term=x) {
  ct <- coeftable(mod); ci <- confint(mod)
  if (!(x %in% rownames(ct))) { R$r[[length(R$r)+1]] <- data.table(tag=sprintf("ff_%s_%s_%s_%s_%s_%s", block, spec, ai, y, ctrlset, term), block=block, spec=spec, ai=ai, outcome=y,
                                term=term, ctrlset=ctrlset, family=family, status="FAILED", note=paste(note, "term dropped (collinear)")); return(invisible(NULL)) }
  dd <- mod$call$data
  row <- data.table(tag=sprintf("ff_%s_%s_%s_%s_%s_%s", block, spec, ai, y, ctrlset, term), block=block, spec=spec, ai=ai, outcome=y, term=term, variable=x, ctrlset=ctrlset,
                    family=family, estimate=ct[x,1], se=ct[x,2], pval=ct[x,4], ci_lo=ci[x,1], ci_hi=ci[x,2], N=nobs(mod),
                    n_areas=length(unique(fixef(mod)$state %||% NA)), within_r2=tryCatch(as.numeric(fitstat(mod, "wr2")[[1]]), error=function(e) NA_real_),
                    vcov=attr(vcov(mod), "type") %||% "", status="ok", note=note)
  R$r[[length(R$r)+1]] <- row; invisible(row) }
nareas <- function(dd) uniqueN(dd$state)
lincomb <- function(mod, vars) { b <- coef(mod)[vars]; V <- vcov(mod)[vars, vars]; e <- sum(b); se <- sqrt(sum(V)); df <- degrees_freedom(mod, "t")
  c(est=e, se=se, p=2*pt(-abs(e/se), df), lo=e-qt(.975, df)*se, hi=e+qt(.975, df)*se) }
mrow <- function(block, spec, ai, y, ctrlset, term, est, se, p, lo, hi, N, family=NA_character_, note="", n_areas=NA_integer_)
  R$r[[length(R$r)+1]] <- data.table(tag=sprintf("ff_%s_%s_%s_%s_%s_%s", block, spec, ai, y, ctrlset, term), block=block, spec=spec, ai=ai, outcome=y, term=term, ctrlset=ctrlset,
                                     family=family, estimate=est, se=se, pval=p, ci_lo=lo, ci_hi=hi, N=N, n_areas=n_areas, status="ok", note=note)
# 09 lead rule: AI(t+1) in place of AI(t-1) on the same sample
lead_rule <- function(block, ai, a, y, dd, ctrl, ctrlset, family) {
  s <- smp(dd, c(y, paste0(a$v, "_l1"), paste0(a$v, "_f1"), ctrl))
  la <- fit(y, paste0(a$v, "_l1"), s, ctrl); le <- fit(y, paste0(a$v, "_f1"), s, ctrl)
  r1 <- rec(block, "leadrule-lag", ai, y, la, paste0(a$v, "_l1"), ctrlset, family, "AI(t-1) on the lead-check sample")
  r2 <- rec(block, "leadrule-lead", ai, y, le, paste0(a$v, "_f1"), ctrlset, family, "AI(t+1) in place of AI(t-1), same sample")
  if (!is.null(r1) && !is.null(r2)) data.table(lag=r1$estimate, lead=r2$estimate, lead_p=r2$pval, clearly_smaller=clearly_smaller(r1$estimate, r2$estimate, r2$pval)) else NULL }

# ======================= C. validation (2023 cross-section) =======================
V <- fread("data/ff_validation_2023.csv")
X23 <- D[year==2023, .(state, A1_lnpost, A2_lnjobs, A3_lncom, A4_comres, A5_epri, A6_tool, A7_power)]
V <- merge(V, X23, by="state")
BEN <- c(epri_dc_mwh_2023="EPRI 2023 data-center MWh", pnnl_facilities="PNNL atlas facilities", pnnl_building_sqft="PNNL atlas building footprint (sqft)",
         pnnl_campus_sqft="PNNL atlas campus footprint (sqft)", epri_dc_pct_ec_2023="EPRI 2023 data-center share of state electricity (%; X8 post hoc)", aei_aui_2026="Anthropic Usage Index (Apr-May 2026)", btos_ai_use_pct_2023_2025="BTOS share of firms using AI, 2023-2025")
val <- rbindlist(lapply(c("A1_lnpost","A2_lnjobs","A3_lncom","A4_comres","A5_epri","A6_tool","A7_power"), function(a) rbindlist(lapply(names(BEN), function(b) {
  ok <- complete.cases(V[, c(a, b), with=FALSE]); ct <- suppressWarnings(cor.test(V[[a]][ok], V[[b]][ok], method="spearman", exact=FALSE))
  data.table(ai_measure=a, benchmark=b, benchmark_label=BEN[[b]], spearman=unname(ct$estimate), pval=ct$p.value, N=sum(ok)) }))))
val[ai_measure=="A5_epri" & benchmark=="epri_dc_mwh_2023", note := "mechanical: A5 is EPRI's own 2023 share"]
fwrite(val, file.path(OUT, "c_validation_spearman.csv"))
g <- V[!is.na(A1_lnpost) & !is.na(epri_dc_mwh_2023)]; g[, `:=`(rank_A1=frank(-A1_lnpost), rank_epri=frank(-epri_dc_mwh_2023))]
g[, rank_gap := rank_A1 - rank_epri]; g <- g[order(-abs(rank_gap))]
fwrite(g[1:10, .(state, rank_A1, rank_epri, rank_gap, A1_lnpost, epri_dc_mwh_2023, N_ranked=nrow(g))], file.path(OUT, "c_rank_gaps_A1_vs_epri.csv"))

# ======================= A. Fang extended in time =======================
S <- D[year %between% c(2018, 2024)]
for (an in c("A1","A2","A7")) { a <- AIL[[an]]; for (ed in c("withEDU","noEDU")) { cf <- if (ed=="withEDU") CF else CFnoEDU; y <- "Y1_lnET"
  x0 <- a$v; x1 <- paste0(a$v, "_l1"); xf <- paste0(a$v, "_f1"); cs <- paste0("CF-", ed)
  d0 <- smp(S, c(y, x0, cf)); rec("A", "A0-fang6", a$tag, y, fit(y, x0, d0, cf, "state", "iid"), x0, cs, note="Fang col. 6: state FE, conventional SEs")
  rec("A", "A1-trend", a$tag, y, fit(y, x0, d0, c(cf, "trend"), "state", "iid"), x0, cs, note="+ linear trend")
  rec("A", "A2-yearFE", a$tag, y, fit(y, x0, d0, cf, "state + year", "iid"), x0, cs, note="trend replaced by year FE")
  d1 <- smp(S, c(y, x1, cf)); rec("A", "A3-lag", a$tag, y, fit(y, x1, d1, cf, "state + year", "iid"), x1, cs, note="AI(t-1)")
  m4 <- fit(y, x1, d1, cf); rec("A", "A4-cluster", a$tag, y, m4, x1, cs, note="AI(t-1), clustered by state (final bridge step)")
  d5 <- smp(S, c(y, x1, xf, cf)); m5 <- fit(y, c(x1, xf), d5, cf)
  rec("A", "A5-leadadded", a$tag, y, m5, x1, cs, note="AI(t-1) with AI(t+1) added"); rec("A", "A5-leadadded", a$tag, y, m5, xf, cs, note="AI(t+1) added alongside AI(t-1)", term=paste0(xf))
  lead_rule("A", a$tag, a, y, S, cf, cs, NA_character_) } }

# ---- distributed lags t..t-3 (family "delays") ----
DL <- list()
for (an in c("A1","A2","A7")) { a <- AIL[[an]]; xs <- c(a$v, paste0(a$v, c("_l1","_l2","_l3")))
  for (yn in c("Y1","Y3","Y5")) { y <- YL[[yn]]; dd <- smp(S, c(y, xs, CF)); m <- fit(y, xs, dd, CF)
    lc <- lincomb(m, xs); w <- wald(m, keep=paste0("^", a$v, "(_l[123])?$"), print=FALSE)
    mrow("F1", "DL-sum", a$tag, y, "CF", "sum_t_to_tm3", lc[["est"]], lc[["se"]], lc[["p"]], lc[["lo"]], lc[["hi"]], nobs(m), "delays", sprintf("years %s; joint F = %.2f (p %.3f)", paste(range(dd$year), collapse="-"), w$stat, w$p), nareas(dd))
    for (x in xs) rec("F1", "DL-coef", a$tag, y, m, x, "CF", NA_character_, "distributed-lag coefficient")
    DL[[length(DL)+1]] <- data.table(ai=a$tag, outcome=y, N=nobs(m), years=paste(range(dd$year), collapse="-"), b_t=coef(m)[xs[1]], b_t1=coef(m)[xs[2]], b_t2=coef(m)[xs[3]], b_t3=coef(m)[xs[4]],
                                     sum=lc[["est"]], sum_se=lc[["se"]], sum_p=lc[["p"]], joint_F=w$stat, joint_p=w$p) } }
fwrite(rbindlist(DL), file.path(OUT, "f1_distributed_lags.csv"))

# ======================= E. primary tests =======================
PRIM <- list(P1="Y3_lnWS", P2="Y1_lnET", P3="Y5_lnGas")
for (an in c("A7","A1")) { a <- AIL[[an]]; x1 <- paste0(a$v, "_l1"); fam <- if (an=="A7") "primary" else NA_character_
  for (pn in names(PRIM)) { y <- PRIM[[pn]]; sp <- paste0(pn, "-")
    da <- smp(S, c(y, x1, ALL)); ma <- fit(y, x1, da, ALL); rec("E", paste0(sp, "a-all"), a$tag, y, ma, x1, "ALL", fam, sprintf("all controls; years %s", paste(range(da$year), collapse="-")))
    rec("E", paste0(sp, "b-fang-sameSample"), a$tag, y, fit(y, x1, da, CF), x1, "CF", NA_character_, "Fang controls on the all-controls sample")
    db <- smp(S, c(y, x1, CF)); rec("E", paste0(sp, "b-fang"), a$tag, y, fit(y, x1, db, CF), x1, "CF", NA_character_, "Fang controls, full sample")
    noep <- setdiff(ALL, "lnEP"); dc <- smp(S, c(y, x1, noep)); rec("E", paste0(sp, "c-noEP"), a$tag, y, fit(y, x1, dc, noep), x1, "ALL-noEP", NA_character_, "all controls without energy price")
    rec("E", paste0(sp, "c-noEP-sameSample"), a$tag, y, fit(y, x1, da, noep), x1, "ALL-noEP", NA_character_, "all controls without energy price, on the (a) sample")
    noepedu <- setdiff(noep, "lnEDU"); S25 <- D[year %between% c(2018, 2025)]; de <- smp(S25, c(y, x1, noepedu))
    rec("E", paste0(sp, "c-noEP-noEDU"), a$tag, y, fit(y, x1, de, noepedu), x1, "ALL-noEP-noEDU", NA_character_, sprintf("no energy price, no EDU; years %s", paste(range(de$year), collapse="-")))
    dn <- smp(S, c(y, x1, setdiff(ALL, "lnEDU"))); rec("E", paste0(sp, "a-all-noEDU"), a$tag, y, fit(y, x1, dn, setdiff(ALL, "lnEDU")), x1, "ALL-noEDU", NA_character_, "all controls without EDU")
    lead_rule("E", a$tag, a, y, S, ALL, paste0("ALL-", pn), fam)
    lead_rule("E", a$tag, a, y, S, CF, paste0("CF-", pn), NA_character_)
    # Y4 with A7/A3 would be mechanical risk: shown once for P-style spec, labelled
  }
  y <- "Y4_renew_share"; d4 <- smp(S, c(y, x1, ALL)); rec("E", "Y4-a-all", a$tag, y, fit(y, x1, d4, ALL), x1, "ALL", NA_character_, if (an=="A7") "MECHANICAL RISK: A7 contains commercial sales" else "Y4 side row")
  y <- "Y2_lnWSG"; d2 <- smp(S, c(y, x1, ALL)); rec("E", "Y2-a-all", a$tag, y, fit(y, x1, d2, ALL), x1, "ALL", NA_character_, "Y2 side row")
  for (y in c("coal_retired_mw","coal_delayed_n")) { d6 <- smp(S, c(y, x1, CF, DRV)); rec("E", "Y6-fang-drv", a$tag, y, fit(y, x1, d6, c(CF, DRV)), x1, "CF+DRV", NA_character_, "Y6 (levels; zeros are real)") } }

# ======================= F2-F7 =======================
CD <- c(CF, DRV)
for (yn in c("Y1","Y3","Y5")) { y <- YL[[yn]]; dd <- smp(S, c(y, "A6_tool_l1", "A7_power_l1", CD)); m <- fit(y, c("A6_tool_l1","A7_power_l1"), dd, CD)
  rec("F2", "tool-vs-power", "A6tool", y, m, "A6_tool_l1", "CF+DRV", "toolpower", "A6 and A7 in one model"); rec("F2", "tool-vs-power", "A7power", y, m, "A7_power_l1", "CF+DRV", "toolpower", "A6 and A7 in one model") }
for (an in c("A1","A7")) { a <- AIL[[an]]; x1 <- paste0(a$v, "_l1"); for (mod in c("hi_re18","caer")) for (yn in c("Y1","Y3")) { y <- YL[[yn]]
  dd <- smp(S, c(y, x1, CD)); dd[, ix := get(x1) * get(mod)]; m <- fit(y, c(x1, "ix"), dd, CD)
  rec("F3", paste0("sat-", mod), a$tag, y, m, "ix", "CF+DRV", "saturation", sprintf("AI(t-1) x %s; slope in base group = %.4f", mod, coef(m)[x1]), term=paste0("AIx", mod))
  # 09 lead rule for the interaction: AI(t+1) and AI(t+1) x group in place of the lag terms, same sample
  xf <- paste0(a$v, "_f1"); ds <- smp(S, c(y, x1, xf, CD)); ds[, `:=`(ix = get(x1) * get(mod), ixf = get(xf) * get(mod))]
  rec("F3", paste0("leadrule-lag-sat-", mod), a$tag, y, fit(y, c(x1, "ix"), ds, CD), "ix", "CF+DRV", "saturation", "interaction with AI(t-1) on the lead-check sample", term=paste0("AIx", mod))
  rec("F3", paste0("leadrule-lead-sat-", mod), a$tag, y, fit(y, c(xf, "ixf"), ds, CD), "ixf", "CF+DRV", "saturation", "interaction with AI(t+1) in place of AI(t-1)", term=paste0("AIleadx", mod)) } }
dd <- smp(S, c("battery_per1000", "A7_power_l1", CD)); rec("F4", "i-A7-battery", "A7power", "battery_per1000", fit("battery_per1000", "A7_power_l1", dd, CD), "A7_power_l1", "CF+DRV", "batteries")
dd <- smp(S, c("add_solar_per1000", "battery_per1000_l1", CD)); rec("F4", "ii-solar-on-battery", "battery", "add_solar_per1000", fit("add_solar_per1000", "battery_per1000_l1", dd, CD), "battery_per1000_l1", "CF+DRV", "batteries")
dd <- smp(S, c("battery_per1000", "add_solar_per1000_l1", CD)); rec("F4", "ii-battery-on-solar", "newsolar", "battery_per1000", fit("battery_per1000", "add_solar_per1000_l1", dd, CD), "add_solar_per1000_l1", "CF+DRV", "batteries")
dd <- smp(S, c("Y3_lnWS", "A7_power_l1", "battery_per1000_l1", CD)); dd[, ix := A7_power_l1 * battery_per1000_l1]
rec("F4", "iii-A7xbattery", "A7power", "Y3_lnWS", fit("Y3_lnWS", c("A7_power_l1", "battery_per1000_l1", "ix"), dd, CD), "ix", "CF+DRV", "batteries", term="A7xbattery")
for (an in c("A1","A7")) { a <- AIL[[an]]; for (h in c("f1","f2")) { y <- paste0("rps_target_", h); dd <- smp(D[year %between% c(2018, 2024)], c(y, a$v, CF))
  rec("F5", paste0("policy-rps-", h), a$tag, y, fit(y, a$v, dd, CF), a$v, "CF", "policy", "rps_target at t+1/t+2 on AI(t)") } }
rl <- c("rps_target", paste0("rps_target_l", 1:3)); for (k in 4:5) D[, (paste0("rps_target_l", k)) := shift(rps_target, k), by=state]; rl <- c(rl, "rps_target_l4", "rps_target_l5")
for (y in c("ln_wind","Y3_lnWS")) { dd <- smp(D, c(y, rl)); m <- fit(y, rl, dd, character(0)); lc <- lincomb(m, rl)
  mrow("F5", "posctrl-rps-lags0-5", "rps", y, "none", "sum_l0_l5", lc[["est"]], lc[["se"]], lc[["p"]], lc[["lo"]], lc[["hi"]], nobs(m), "poscontrol", sprintf("years %s; lag-5 coef %.3f (p %.3f)", paste(range(dd$year), collapse="-"), coef(m)["rps_target_l5"], coeftable(m)["rps_target_l5", 4]), nareas(dd))
  for (x in rl) rec("F5", "posctrl-coef", "rps", y, m, x, "none", NA_character_, "RPS lag coefficient") }
# F6: census divisions
Dv <- D[, .(gen_ws=sum(gen_wind_mwh + gen_solar_mwh), re_bbtu=sum(re_bbtu), dc_jobs=sum(dc_jobs), total_jobs=sum(total_jobs), sales_com=sum(sales_com_mwh), sales_res=sum(sales_res_mwh),
            pop=sum(population), gdp=sum(gdp_real_musd2017), epu=weighted.mean(epu_composite, population), ep=weighted.mean(ep_tetcd, population), edu=weighted.mean(edu_bach_per1000, population),
            n=.N), by=.(division, year)]
Dv[, `:=`(Y3_lnWS=log(gen_ws), Y1_lnET=log(re_bbtu), lnEPU=log(epu), lnEP=log(ep), lnGDP=log(gdp), lnPOP=log(pop/1000), lnEDU=log(edu), dcp=dc_jobs/total_jobs*1000, compc=sales_com/pop, comres=log(sales_com)-log(sales_res))]
okv <- complete.cases(Dv[, .(dcp, compc, comres)]); pv <- prcomp(scale(as.matrix(Dv[okv, .(dcp, compc, comres)])))
Dv[okv, A7_power := sign(sum(pv$rotation[, 1])) * pv$x[, 1]]  # X7 sign rule
setorder(Dv, division, year); Dv[, A7_power_l1 := shift(A7_power), by=division]
for (pn in c("P1","P2")) { y <- PRIM[[pn]]; dd <- smp(Dv[year %between% c(2018, 2024)], c(y, "A7_power_l1", CF)); dd[, state := division]
  rec("F6", paste0(pn, "-division"), "A7power", y, fit(y, "A7_power_l1", dd, CF, "state + year", ~state), "A7_power_l1", "CF", "division", "9 census divisions; clustered by division (9 clusters)")
  rec("F6", paste0(pn, "-division-iid"), "A7power", y, fit(y, "A7_power_l1", dd, CF, "state + year", "iid"), "A7_power_l1", "CF", NA_character_, "9 census divisions; conventional SEs") }
fwrite(data.table(loading=pv$rotation[, 1] * sign(sum(pv$rotation[, 1])), component=rownames(pv$rotation)), file.path(OUT, "f6_division_A7_loadings.csv"))
# F7: event study of A2 and A3 around tax-break adoption
D[, adopt_year := fifelse(!is.na(first_effective_year) & first_effective_year %between% c(2016, 2025), first_effective_year, NA_real_)]
D[, ev := pmin(pmax(year - adopt_year, -3), 3)]
for (k in c(-3, -2, 0, 1, 2, 3)) D[, (sprintf("ev_%s", sub("-", "m", k))) := as.integer(!is.na(ev) & ev == k)]
EVV <- c("ev_m3","ev_m2","ev_0","ev_1","ev_2","ev_3"); ES <- list()
for (y in c("A2_lnjobs","A3_lncom")) { dd <- smp(D, c(y)); m <- fit(y, EVV, dd, character(0))
  wp <- wald(m, keep="^ev_[0-3]$", print=FALSE); wpre <- wald(m, keep="^ev_m", print=FALSE)
  mrow("F7", "event-post-jointF", "taxbreak", y, "none", "post_jointF", wp$stat, NA, wp$p, NA, NA, nobs(m), "firststage", sprintf("pre joint F = %.2f (p %.3f); adopters %d", wpre$stat, wpre$p, uniqueN(D[!is.na(adopt_year)]$state)), nareas(dd))
  ct <- coeftable(m); ES[[y]] <- data.table(outcome=y, term=rownames(ct), estimate=ct[,1], se=ct[,2], pval=ct[,4], N=nobs(m), post_F=wp$stat, post_p=wp$p, pre_F=wpre$stat, pre_p=wpre$p) }
fwrite(rbindlist(ES), file.path(OUT, "f7_event_study.csv"))
fwrite(unique(D[!is.na(adopt_year), .(state, adopt_year, d6_confidence)]), file.path(OUT, "f7_adopters.csv"))

# ======================= G1, G2 =======================
for (pn in names(PRIM)) { y <- PRIM[[pn]]; x1 <- "A7_power_l1"; da <- smp(S, c(y, x1, ALL)); da[, t := year - 2018]
  rec("G1", paste0(pn, "-statetrends"), "A7power", y, fit(y, x1, da, ALL, "state[t] + year"), x1, "ALL", NA_character_, "all controls + state linear trends")
  for (pl in list(c("petcare","lnPet_l1"), c("distillery","lnDist_l1"))) { for (cs in c("ALL","CF")) { ctl <- if (cs=="ALL") ALL else CF
    dd <- smp(S, c(y, pl[2], ctl)); rec("G2", paste0(pn, "-placebo-", cs), pl[1], y, fit(y, pl[2], dd, ctl), pl[2], cs, NA_character_, "ln industry employment (t-1) in place of A7(t-1)") }
    dd <- smp(S, c(y, pl[2], ALL)); dd[, t := year - 2018]
    rec("G2", paste0(pn, "-placebo-ALL-statetrends"), pl[1], y, fit(y, pl[2], dd, ALL, "state[t] + year"), pl[2], "ALL", NA_character_, "placebo + state linear trends") } }

# ---- G1b (post hoc diagnostic, X9): leave-one-state-out for P1-P3 (a) ----
LOO <- list()
for (pn in names(PRIM)) { y <- PRIM[[pn]]; da <- smp(S, c(y, "A7_power_l1", ALL))
  for (s in unique(da$state)) LOO[[length(LOO)+1]] <- data.table(test=pn, outcome=y, dropped=s, estimate=coef(fit(y, "A7_power_l1", da[state != s], ALL))[["A7_power_l1"]]) }
LOO <- rbindlist(LOO); fwrite(LOO, file.path(OUT, "g1b_leave_one_state_out.csv"))

# ---- G5 ladder for P1 (A7 -> Y3): Fang spec to all controls and state trends; DML added by the table script ----
y <- "Y3_lnWS"; x0 <- "A7_power"; x1 <- "A7_power_l1"
d0 <- smp(S, c(y, x0, CF)); d1 <- smp(S, c(y, x1, CF)); da <- smp(S, c(y, x1, ALL)); da[, t := year - 2018]
rec("G5", "1-fang6", "A7power", y, fit(y, x0, d0, CF, "state", "iid"), x0, "CF", note="Fang spec: AI(t), state FE, conventional SEs")
rec("G5", "2-trend", "A7power", y, fit(y, x0, d0, c(CF, "trend"), "state", "iid"), x0, "CF", note="+ linear trend")
rec("G5", "3-yearFE", "A7power", y, fit(y, x0, d0, CF, "state + year", "iid"), x0, "CF", note="+ year FE")
rec("G5", "4-lag", "A7power", y, fit(y, x1, d1, CF, "state + year", "iid"), x1, "CF", note="+ AI(t-1)")
rec("G5", "5-allcontrols", "A7power", y, fit(y, x1, da, ALL), x1, "ALL", note="+ all controls, clustered by state")
rec("G5", "6-statetrends", "A7power", y, fit(y, x1, da, ALL, "state[t] + year"), x1, "ALL", note="+ state linear trends")

# ======================= G4 Oster =======================
# Within (FE-demeaned) variables; psacalc-style delta for beta = 0 (Oster 2019, JBES, Prop. 2 / Stata psacalc), R_max = 1.3 x R-tilde.
OS <- list()
for (pn in c("P1","P2")) { y <- PRIM[[pn]]; x <- "A7_power_l1"; da <- smp(S, c(y, x, ALL))
  ro <- fit(y, x, da, CF); rf <- fit(y, x, da, ALL)                     # restricted (Fang controls) and full (all controls), same sample
  b0 <- coef(ro)[[x]]; bt <- coef(rf)[[x]]; R0 <- as.numeric(fitstat(ro, "wr2")); Rt <- as.numeric(fitstat(rf, "wr2")); Rmax <- min(1.3 * Rt, 1)
  dm <- demean(as.matrix(da[, c(y, x), with=FALSE]), da[, .(state, year)])  # two-way within transformation
  sy2 <- var(dm[, 1]); sx2 <- var(dm[, 2])
  xr <- demean(as.matrix(da[, x, with=FALSE]), da[, .(state, year)]); Zr <- demean(as.matrix(da[, ..CF]), da[, .(state, year)])
  tx <- var(resid(lm(xr ~ Zr)))                                           # tau_x: variance of x net of the observed (restricted) controls, as psacalc
  bb <- 0                                                                 # hypothesised beta
  num <- (bt - bb) * (Rt - R0) * sy2 * tx + (bt - bb) * sx2 * tx * (b0 - bt)^2 + 2 * (bt - bb)^2 * (tx * (b0 - bt) * sx2) + (bt - bb)^3 * (tx * sx2 - tx^2)
  den <- (Rmax - Rt) * sy2 * (b0 - bt) * sx2 + (bt - bb) * (Rmax - Rt) * sy2 * (sx2 - tx) + (bt - bb)^2 * (tx * (b0 - bt) * sx2) + (bt - bb)^3 * (tx * sx2 - tx^2)
  delta <- num / den
  bstar <- bt - (b0 - bt) * (Rmax - Rt) / (Rt - R0)                       # Oster's delta = 1 approximation (eq. in Section 3.2)
  OS[[pn]] <- data.table(test=pn, outcome=y, beta_restricted=b0, R2_restricted_within=R0, beta_full=bt, R2_full_within=Rt, R_max=Rmax, delta_for_beta0=delta,
                         beta_star_delta1_approx=bstar, N=nobs(rf), note="restricted = A7(t-1) + Fang controls; full = all controls; both two-way FE on the all-controls sample") }
fwrite(rbindlist(OS), file.path(OUT, "g4_oster.csv"))

# ======================= H. Georgia =======================
res <- rbindlist(R$r, fill=TRUE)
GA <- list()
for (pn in c("P1","P2")) { y <- PRIM[[pn]]; r <- res[block=="E" & spec==paste0(pn, "-a-all") & ai=="A7power"]
  dA <- D[state=="GA" & year==2024, A7_power_l1] - D[state=="GA" & year==2018, A7_power_l1]
  dY <- D[state=="GA" & year==2024, get(y)] - D[state=="GA" & year==2018, get(y)]
  GA[[pn]] <- data.table(test=pn, outcome=y, coef=r$estimate, coef_lo=r$ci_lo, coef_hi=r$ci_hi, ga_change_A7_2017_2023=dA, implied_change=r$estimate*dA,
                         implied_lo=min(r$ci_lo*dA, r$ci_hi*dA), implied_hi=max(r$ci_lo*dA, r$ci_hi*dA), actual_change_2018_2024=dY,
                         note="log points; implied = coefficient x Georgia's change in A7(t-1); not a forecast") }
fwrite(rbindlist(GA), file.path(OUT, "h_georgia_implied_vs_actual.csv"))
prof <- rbindlist(lapply(c("A1_lnpost","A3_lncom","A5_epri","A7_power"), function(v) rbindlist(lapply(c(2018, if (v %in% c("A1_lnpost","A3_lncom","A7_power")) 2025 else 2024), function(yy) {
  x <- D[year==yy & !is.na(get(v)), .(state, val=get(v))]; x[, rank := frank(-val, ties.method="min")]
  data.table(measure=v, year=yy, ga_value=x[state=="GA", val], ga_rank=x[state=="GA", rank], n_ranked=nrow(x)) }))))
fwrite(prof, file.path(OUT, "h_georgia_profile.csv"))

# ======================= BH within families, decision rule =======================
res[, qval := NA_real_]
for (f in setdiff(unique(na.omit(res$family)), "")) { i <- which(res$family==f & res$status=="ok" & !grepl("^leadrule", res$spec) & !is.na(res$pval)); res[i, qval := p.adjust(pval, "BH")] }
fwrite(res, file.path(OUT, "ff_results.csv"))
print(res[block %in% c("E") & grepl("a-all$|b-fang$", spec), .(spec, ai, outcome, est=signif(estimate,3), p=round(pval,3), q=round(qval,3), N)])
print(res[block=="A" & grepl("A0|A4", spec), .(spec, ai, ctrlset, est=signif(estimate,3), p=round(pval,3), N)])
print(res[!is.na(qval), .(block, spec, ai, outcome, term, est=signif(estimate,3), p=round(pval,3), q=round(qval,3), N)])
cat("DONE\n")
