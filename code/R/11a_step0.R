#!/usr/bin/env Rscript
# 11a_step0.R: prompts/11_fang_focus.md Step 0. Recompute the four starting-point numbers from the inputs 09 used
# (EXPERIMENTS.md section 15.0) and stop if any differs from the expected value beyond rounding.
# Usage: Rscript code/R/11a_step0.R --date YYYY-MM-DD
source("code/R/09_common.R")
date_arg <- parse_date(); OUT <- file.path("results", date_arg, "fang_focus", "tables"); dir.create(OUT, recursive=TRUE, showWarnings=FALSE)
need(c("data/fang_panel.csv","data/seds_old_basis.csv", sprintf("data/raw/bls/placebo/qcew_%d_812910.csv", 2018:2021)))

d <- fread("data/fang_panel.csv"); sb <- fread("data/seds_old_basis.csv")
d <- merge(d, sb[, .(state, year, RETCB_arch2021)], by=c("state","year"), all.x=TRUE)
d <- d[year %between% c(2018, 2021)]
d[, `:=`(lnET=log(re_bbtu), lnET_arch=log(RETCB_arch2021), lnAIp=log(ai_postings), lnEPU=log(epu_composite), lnEP=log(ep_tetcd),
         lnGDP=log(gdp_real_musd2017), lnPOP=log(population/1000), lnEDU=log(edu_bach_per1000), trend=year-2018)]
fp <- data.table(fips=sprintf("%02d", c(1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,49,50,51,53,54,55,56)),
                 state=c("AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"))
q <- rbindlist(lapply(2018:2021, function(y) { x <- fread(sprintf("data/raw/bls/placebo/qcew_%d_812910.csv", y), colClasses=list(character="area_fips"))
  x[agglvl_code==58 & own_code==5 & grepl("000$", area_fips) & area_fips!="US000", .(fips=substr(area_fips,1,2), year=y, emp=annual_avg_emplvl)] }))
q <- merge(q, fp, by="fips")[, .(state, year, lnPet=log(fifelse(emp > 0, emp, NA_real_)))]
d <- merge(d, q, by=c("state","year"), all.x=TRUE)

CF <- c("lnEPU","lnEP","lnGDP","lnPOP","lnEDU")
f6 <- function(y, x, dd, extra=character(0)) feols(as.formula(paste(y, "~", paste(c(x, CF, extra), collapse=" + "), "| state")), data=dd, vcov="iid")
chk <- function(lab, mod, x, eb, ep) { ct <- coeftable(mod)
  data.table(check=lab, variable=x, estimate=ct[x,1], se=ct[x,2], pval=ct[x,4], N=mod$nobs, expected_beta=eb, expected_p=ep,
             match=abs(round(ct[x,1], 4) - eb) <= 0.0001 & abs(round(ct[x,4], 3) - ep) <= 0.001) }
res <- rbind(
  chk("Fang col. 6, June 2023 SEDS", f6("lnET_arch", "lnAIp", d), "lnAIp", 0.0348, 0.057),
  chk("Fang col. 6, current SEDS", f6("lnET", "lnAIp", d), "lnAIp", -0.0188, 0.317),
  chk("+ linear trend, June 2023 SEDS", f6("lnET_arch", "lnAIp", d, "trend"), "lnAIp", -0.0419, 0.121),
  chk("Pet-care placebo, June 2023 SEDS", f6("lnET_arch", "lnPet", d[!is.na(lnPet)]), "lnPet", 0.298, 0.003))
res[, tag := sprintf("ff_step0_fang6_%s_iid_51s2018_2021_%s", c("aipostings","aipostings","aipostings","petcare"), c("arch","cur","arch-trend","arch"))]
res[, status := fifelse(match, "ok", "FAILED")]
fwrite(res, file.path(OUT, "step0_checks.csv")); print(res[, .(check, estimate=round(estimate,4), p=round(pval,3), N, expected_beta, expected_p, match)])
if (!all(res$match)) stop("Step 0 does not match the expected values; stop and report.")
cat("STEP0 OK\n")
