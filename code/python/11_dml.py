#!/usr/bin/env python3
"""G3 double/debiased ML for P1-P3 (EXPERIMENTS.md section 15.6), on first-differenced data (Clarke & Polselli).

Usage: python3 code/python/11_dml.py <date YYYY-MM-DD> [variant]
  variant "11b" (EXPERIMENTS 15.10, X14): reads ff_analysis_panel_11b.csv and uses dc_incentive in place of D6_taxbreak

Reads  results/<date>/fang_focus/tables/ff_analysis_panel.csv (written by code/R/11b_fang_focus.R)
Writes results/<date>/fang_focus/tables/g3_dml.csv

Partially linear model: dY_t = theta * dA7_(t-1) + g(X) + e, with X = first differences of Fang controls, 09d drivers,
D3 (weather), D6, D7, the first lags of those differences, and year dummies. D4 (gas price to power) is left out (pre-registered).
DoubleMLData with cluster_cols='state': folds are drawn by state (5 folds) and SEs are clustered by state; 5 repetitions,
median aggregation. Learners for both nuisance functions: lasso, random forest, gradient boosting, and a stacked ensemble.
First-difference OLS on the same sample and controls (clustered by state) is reported alongside.
"""
import sys, warnings
import numpy as np, pandas as pd
import doubleml as dml
import statsmodels.formula.api as smf
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LassoCV, RidgeCV
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor, StackingRegressor

warnings.filterwarnings("ignore")
SEED = 20261125
CF = ["lnEPU", "lnEP", "lnGDP", "lnPOP", "lnEDU"]
DRV = ["rps_target", "drv_solar_lcoe", "drv_wind_lcoe", "drv_solar_itc", "drv_wind_ptc", "drv_gas_hh"]
D3D6D7 = ["lnHDD", "lnCDD", "pdsi", "D6_taxbreak", "D7_retail_trend"]
CTRL = CF + DRV + D3D6D7
PRIM = {"P1": "Y3_lnWS", "P2": "Y1_lnET", "P3": "Y5_lnGas"}


def learners():
    lasso = make_pipeline(StandardScaler(), LassoCV(cv=5, random_state=SEED, max_iter=20000))
    rf = RandomForestRegressor(n_estimators=500, min_samples_leaf=5, random_state=SEED, n_jobs=-1)
    gb = HistGradientBoostingRegressor(random_state=SEED)
    ens = StackingRegressor([("lasso", make_pipeline(StandardScaler(), LassoCV(cv=5, random_state=SEED, max_iter=20000))),
                             ("rf", RandomForestRegressor(n_estimators=500, min_samples_leaf=5, random_state=SEED, n_jobs=-1)),
                             ("gb", HistGradientBoostingRegressor(random_state=SEED))], final_estimator=RidgeCV(), cv=5)
    return {"lasso": lasso, "random_forest": rf, "gradient_boosting": gb, "ensemble": ens}


def main(date, variant=""):
    global CTRL
    tab = f"results/{date}/fang_focus/tables"
    if variant == "11b":
        CTRL = [c if c != "D6_taxbreak" else "dc_incentive" for c in CTRL]
    P = pd.read_csv(f"{tab}/ff_analysis_panel{'_11b' if variant == '11b' else ''}.csv").sort_values(["state", "year"])
    g = P.groupby("state")
    D = P[["state", "year"]].copy()
    for v in CTRL:
        D[f"d_{v}"] = g[v].diff()
        D[f"d_{v}_l1"] = D.groupby("state")[f"d_{v}"].shift(1)
    D["dA7_l1"] = g["A7_power_l1"].diff()
    for y in PRIM.values():
        D[f"d_{y}"] = g[y].diff()
    yd = pd.get_dummies(D.year, prefix="yr", drop_first=True, dtype=float)
    D = pd.concat([D, yd], axis=1)
    X = [c for c in D.columns if c.startswith("d_") and not any(c == f"d_{y}" for y in PRIM.values())] + list(yd.columns)
    rows = []
    for pn, y in PRIM.items():
        dd = D[D.year.between(2018, 2024)].dropna(subset=[f"d_{y}", "dA7_l1"] + [c for c in X if not c.startswith("yr_")]).copy()
        xs = [c for c in X if dd[c].std() > 0]
        # first-difference OLS, same sample and controls, clustered by state
        f = smf.ols(f"Q('d_{y}') ~ dA7_l1 + " + " + ".join(f"Q('{c}')" for c in xs), data=dd).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.state)[0]})
        ci = f.conf_int().loc["dA7_l1"]
        rows.append(dict(test=pn, outcome=y, method="FD-OLS", theta=f.params["dA7_l1"], se=f.bse["dA7_l1"], pval=f.pvalues["dA7_l1"], ci_lo=ci[0], ci_hi=ci[1],
                         N=int(f.nobs), n_states=dd.state.nunique(), years=f"{dd.year.min()}-{dd.year.max()}"))
        data = dml.DoubleMLData(dd[[f"d_{y}", "dA7_l1", "state"] + xs], y_col=f"d_{y}", d_cols="dA7_l1", x_cols=xs, cluster_cols="state")
        for name, lrn in learners().items():
            np.random.seed(SEED)
            m = dml.DoubleMLPLR(data, ml_l=lrn, ml_m=__import__("sklearn").base.clone(lrn), n_folds=5, n_rep=5)
            m.fit()
            ci = m.confint().iloc[0]
            rows.append(dict(test=pn, outcome=y, method=f"DML-{name}", theta=m.coef[0], se=m.se[0], pval=m.pval[0], ci_lo=ci.iloc[0], ci_hi=ci.iloc[1],
                             N=len(dd), n_states=dd.state.nunique(), years=f"{dd.year.min()}-{dd.year.max()}"))
            print(pn, name, round(m.coef[0], 4), round(m.pval[0], 3), flush=True)
    out = pd.DataFrame(rows)
    out["tag"] = ("ff11b_G3_" if variant == "11b" else "ff_G3_") + out.test + "_" + out.method + "_A7power_FD_cl-state"
    out["status"] = "ok"
    out["note"] = ("post hoc (11b): dc_incentive in place of D6; " if variant == "11b" else "") + "first differences; controls = d(CF, DRV, D3, D6, D7) + their first lags + year dummies; D4 excluded; folds by state, 5 x 5-fold, median"
    out.to_csv(f"{tab}/g3_dml{'_11b' if variant == '11b' else ''}.csv", index=False)
    print(out.round(4).to_string())


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
