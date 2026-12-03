#!/usr/bin/env Rscript
# 13a_fixes.R: prompt 13, Part 1 (verify and correct; no new models except the registered EPU aggregation check, EXPERIMENTS.md 17.1).
#   1. verify.csv: QCEW 518210 cells (panel vs raw), six EIA generation state-years (panel vs EIA file),
#      Fang column 6 on the June 2023 SEDS under five EPU choices (expected values from the audit).
#   4. Fang column 6 with the composite EPU aggregated three other ways (annual median, December value, mean of monthly logs).
#   Also: share of each EPU series' within-state variance in 2018-2021 that is common to all states (for docs/<date>/epu-methods.md).
# Output: results/<date>/final_tests/. Usage: Rscript code/R/13a_fixes.R --date YYYY-MM-DD
source("code/R/09_common.R")
suppressPackageStartupMessages(library(readxl))
date_arg <- parse_date()
OUT <- file.path("results", date_arg, "final_tests"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
need(c("data/out/state_panel_2015_2025.csv", "data/eia/eia_generation_state_annual.xlsx", "data/fang_panel.csv", "data/seds_old_basis.csv",
       "data/raw/epu/State_Policy_Uncertainty.xlsx", sprintf("data/raw/bls/qcew_%d_518210.csv", 2015:2025)))
TAG <- "post hoc (13)"

V <- list()
vrow <- function(check, item, expected, observed, tol, note="") {
  ok <- !is.na(expected) && !is.na(observed) && abs(expected - observed) <= tol
  V[[length(V)+1]] <<- data.table(method=sprintf("f13_verify_%s", check), check=check, item=item, expected=expected, observed=observed,
                                  tolerance=tol, match=ok, status="ok", note=paste(TAG, note, sep="; ")) }

# ---------- 1a. QCEW 518210 private state cells (panel vs raw) ----------
PN <- fread("data/out/state_panel_2015_2025.csv")
# State FIPS codes (2-digit) for the QCEW area_fips prefix
FIPS <- data.table(fips=c("01","02","04","05","06","08","09","10","11","12","13","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","44","45","46","47","48","49","50","51","53","54","55","56"),
                   state=c("AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"))
Q <- rbindlist(lapply(2015:2025, function(y) {
  q <- fread(sprintf("data/raw/bls/qcew_%d_518210.csv", y), colClasses=list(character=c("area_fips","disclosure_code")))
  q <- q[own_code==5 & agglvl_code==58 & substr(area_fips, 3, 5)=="000"]
  q[, fips := substr(area_fips, 1, 2)]; q <- merge(q, FIPS, by="fips")
  q[, .(state, year=y, raw_jobs=annual_avg_emplvl, raw_disc=disclosure_code)] }))
QC <- merge(PN[, .(state, year, dc_jobs, dc_suppressed)], Q, by=c("state","year"), all.x=TRUE)
QC1 <- QC[dc_suppressed==0]
n_match <- QC1[, sum(!is.na(raw_jobs) & dc_jobs == raw_jobs)]
vrow("qcew518210", sprintf("non-suppressed state-year cells matching raw (of %d)", nrow(QC1)), 557, n_match, 0, "panel dc_jobs vs raw annual_avg_emplvl, own 5, agglvl 58")
vrow("qcew518210", "non-suppressed cell count", 557, nrow(QC1), 0, "51 areas x 2015-2025 minus suppressed")
fwrite(QC, file.path(OUT, "verify_qcew_cells.csv"))

# ---------- 1b. EIA generation, six state-years, every fuel column ----------
G <- as.data.table(read_excel("data/eia/eia_generation_state_annual.xlsx", skip=1)); setnames(G, c("year","state","producer","source","mwh"))
G <- G[producer=="Total Electric Power Industry"][, state := toupper(trimws(state))]
gmap <- c(Total="gen_total_mwh", Coal="gen_coal_mwh", `Natural Gas`="gen_gas_mwh", Petroleum="gen_petroleum_mwh", `Other Gases`="gen_othergas_mwh",
          Nuclear="gen_nuclear_mwh", `Hydroelectric Conventional`="gen_hydro_mwh", Wind="gen_wind_mwh", `Solar Thermal and Photovoltaic`="gen_solar_mwh",
          Geothermal="gen_geothermal_mwh", `Wood and Wood Derived Fuels`="gen_wood_mwh", `Other Biomass`="gen_otherbio_mwh",
          `Pumped Storage`="gen_pumpedstorage_mwh", Other="gen_other_mwh")
for (sy in list(c("GA",2025), c("VA",2024), c("TX",2023), c("IA",2020), c("CA",2019), c("ND",2022))) {
  s <- sy[1]; y <- as.integer(sy[2])
  for (src in names(gmap)) { e <- G[state==s & year==y & source==src, sum(mwh)]; if (length(e)==0 || is.na(e)) e <- 0
    o <- PN[state==s & year==y][[gmap[[src]]]]
    vrow("eia_generation", sprintf("%s %d %s", s, y, src), e, o, 0.5, "panel vs data/eia/eia_generation_state_annual.xlsx, Total Electric Power Industry") } }

# ---------- 1c. Fang column 6 on the June 2023 SEDS, five EPU choices ----------
d <- fread("data/fang_panel.csv"); sb <- fread("data/seds_old_basis.csv")
d <- merge(d, sb[, .(state, year, RETCB_arch2021)], by=c("state","year"), all.x=TRUE)[year %between% c(2018, 2021)]
d[, `:=`(lnET_arch=log(RETCB_arch2021), lnAIp=log(ai_postings), lnEPU=log(epu_composite), lnEPUS=log(epu_state), lnEPUN=log(epu_national),
         lnEP=log(ep_tetcd), lnGDP=log(gdp_real_musd2017), lnPOP=log(population/1000), lnEDU=log(edu_bach_per1000))]
OTH <- c("lnEP","lnGDP","lnPOP","lnEDU")
EXP <- list(composite=list(c("lnEPU", OTH), 0.0348), none=list(OTH, 0.0320), state=list(c("lnEPUS", OTH), 0.0304),
            national=list(c("lnEPUN", OTH), 0.0370), `state + national`=list(c("lnEPUS","lnEPUN", OTH), 0.0314))
F6 <- list()
f6 <- function(ctl, dd) feols(as.formula(paste("lnET_arch ~ lnAIp +", paste(ctl, collapse=" + "), "| state")), data=dd, vcov="iid")
for (k in names(EXP)) { m <- f6(EXP[[k]][[1]], d)
  vrow("fang_col6_epu", paste("June 2023 SEDS, EPU", k), EXP[[k]][[2]], round(coef(m)[["lnAIp"]], 4), 0, sprintf("N %d; state FE; iid SEs", nobs(m)))
  F6[[k]] <- data.table(epu=k, estimate=coef(m)[["lnAIp"]], se=se(m)[["lnAIp"]], pval=pvalue(m)[["lnAIp"]], N=nobs(m)) }
VV <- rbindlist(V)
fwrite(VV, file.path(OUT, "verify.csv"))
cat("verify: ", sum(VV$match), "of", nrow(VV), "rows match\n"); print(VV[match==FALSE])

# ---------- 4. EPU aggregation variants (post hoc check, 17.1) ----------
X <- as.data.table(read_excel("data/raw/epu/State_Policy_Uncertainty.xlsx"))
M <- melt(X, id.vars=c("year","month"), variable.name="series", value.name="v")
M[, state := substr(series, nchar(as.character(series))-1, nchar(as.character(series)))]
M[, measure := sub("^EPU_(National|State|Composite).*$", "\\1", series)]
A <- M[measure=="Composite" & year %between% c(2018, 2021), .(epu_mean=mean(v, na.rm=TRUE), epu_median=median(v, na.rm=TRUE), epu_dec=v[month==12],
                                                              epu_meanlog=mean(log(v), na.rm=TRUE), n=sum(!is.na(v))), by=.(state, year)]
stopifnot(all(A$n==12))
d2 <- merge(d, A, by=c("state","year"))
stopifnot(max(abs(d2$epu_mean - d2$epu_composite)) < 1e-6)
AG <- list(`annual mean (as run)`=log(d2$epu_mean), `annual median`=log(d2$epu_median), `December value`=log(d2$epu_dec), `mean of monthly logs`=d2$epu_meanlog)
E4 <- rbindlist(lapply(names(AG), function(k) { d2[, lnEPUx := AG[[k]]]; m <- f6(c("lnEPUx", OTH), d2); ci <- confint(m)
  data.table(method=sprintf("f13_part1-4_fang6-arch_aipostings_epu-%s", gsub("[^a-z]+", "-", tolower(k))), check="Fang col. 6, June 2023 SEDS, composite EPU aggregation",
             aggregation=k, estimate=coef(m)[["lnAIp"]], se=se(m)[["lnAIp"]], pval=pvalue(m)[["lnAIp"]], ci_lo=ci["lnAIp",1], ci_hi=ci["lnAIp",2], N=nobs(m),
             n_states=length(fixef(m)$state), status="ok", note=paste(TAG, "state FE; iid SEs; only the EPU aggregation changes")) }))
b0 <- E4[1, estimate]; E4[, `:=`(move_vs_asrun=estimate - b0, move_in_se=(estimate - b0) / E4[1, se], gap_closed_share=(estimate - b0) / (0.0531 - b0))]
fwrite(E4, file.path(OUT, "part1_epu_aggregation.csv")); print(E4[, .(aggregation, est=round(estimate,4), p=round(pval,3), move=round(move_vs_asrun,4), gap=round(gap_closed_share,3))])

# ---------- EPU: share of within-state variance common to all states, 2018-2021 ----------
CS <- rbindlist(lapply(c("epu_composite","epu_state","epu_national"), function(v) { z <- d[, .(state, year, x=log(get(v)))]
  r1 <- resid(feols(x ~ 1 | state, z)); r2 <- resid(feols(x ~ 1 | state + year, z))
  data.table(series=v, within_var=var(r1), after_year_fe_var=var(r2), common_share=1 - var(r2)/var(r1),
             corr_with_2020=cor(z$x, as.numeric(z$year==2020)), mean_ln=mean(z$x)) }))
CS[, natl_mean_level := sapply(series, function(v) paste(d[, round(mean(get(v)), 0), by=year]$V1, collapse="/"))]
fwrite(CS, file.path(OUT, "part1_epu_common_share.csv")); print(CS)
cat("done 13a\n")
