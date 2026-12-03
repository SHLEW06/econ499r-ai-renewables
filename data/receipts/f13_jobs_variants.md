# Receipt: data-center jobs, NAICS 2022 break and three variants (prompt 13, Part 2.1)

**Written 2026-12-02. The county list and rule below were written before variant (c) was built.**

## Source
BLS QCEW annual averages, NAICS 518210, private ownership (`own_code` 5): `data/raw/bls/qcew_<year>_518210.csv`, 2014-2025 (see `data/receipts/bls_qcew.md`). State rows: `agglvl_code` 58. County rows: `agglvl_code` 78. National row: `area_fips` US000, `agglvl_code` 18. QCEW uses NAICS 2022 from 2022 data on; U.S. private 518210 jobs rose 20.1% in 2022 (BLS over-the-year change), against 1.5-7.5% in 2015-2021.

## Variables (built by `econ499r_starter/scripts/build_final_tests_data.py` into `data/f13_jobs_variants.csv`)
- `ln_jobs` = ln(state private 518210 jobs). Suppressed cells (disclosure code N) stay NA.
- `dc_break22` = [ln jobs(s, 2022) − ln jobs(s, 2021)] − [ln jobs(US, 2022) − ln jobs(US, 2021)]: each state's 2021→2022 log change minus the national one. NA if either state year is suppressed.
- **Variant (a), `A2a`:** `ln_jobs` with 2022 set to NA (the year of the code change). As a lagged regressor, AI(t−1) is then missing for t = 2023, so models with variant (a) drop outcome year 2023 (AI 2022) as well; the 2023→2024 lag uses 2023 jobs, already on NAICS 2022.
- **Variant (b), `A2b`:** `ln_jobs − dc_break22 × 1[year ≥ 2022]`. This removes each state's excess 2021→2022 jump (relative to the nation) from 2022 on, as a state-specific post-2021 level shift. The national part of the jump is absorbed by year effects. It assumes the whole excess jump is reclassification; real 2022 growth beyond the national rate is removed too.
- **Variant (c), `A2c`:** ln(sum of private 518210 jobs over the state's campus counties), defined below. If any campus county in a state is suppressed in a year, the state-year is NA (no imputation, no partial sums).

## Campus-county list (variant c): rule and source
- **Rule:** every county containing at least one facility in the **campus layer** of the PNNL IM3 U.S. data-center atlas. No size threshold is applied beyond PNNL's campus classification.
- **Source:** `data/raw/pnnl_im3/im3_us_data_center_locations_74ab37d_dl2026-11-25.gpkg` (GitHub commit 74ab37d, OSTI 2550666; downloaded 2026-11-25 in prompt 11), SHA-256 `1c0d8c206eb2070785e594784fda90f615e6ed7fd9646d67e1a9de237b8cc9f4`. Layer `campus`: 135 facilities in 73 counties of 27 states.
- **Known limits:** the atlas is a 2024-2025 snapshot, so the list is fixed over time (counties that got campuses late count in every year). Some campus counties also hold offices (Fulton, GA; Maricopa, AZ; Franklin, OH). QCEW counts jobs where payroll is reported, which for some campuses is a headquarters county.
- The full list (state, county FIPS, county, campuses, campus footprint in million sq ft):

| State | County FIPS | County | Campuses | Footprint (M sq ft) |
|---|---|---|---:|---:|
| AL | 01071 | Jackson County | 1 | 7.58 |
| AL | 01073 | Jefferson County | 1 | 0.67 |
| AL | 01089 | Madison County | 1 | 14.44 |
| AZ | 04013 | Maricopa County | 8 | 33.96 |
| CA | 06037 | Los Angeles County | 1 | 0.03 |
| CA | 06073 | San Diego County | 1 | 0.01 |
| CA | 06085 | Santa Clara County | 1 | 0.14 |
| GA | 13097 | Douglas County | 1 | 2.61 |
| GA | 13121 | Fulton County | 3 | 2.06 |
| GA | 13135 | Gwinnett County | 1 | 1.45 |
| GA | 13215 | Muscogee County | 1 | 0.42 |
| GA | 13217 | Newton County | 1 | 9.03 |
| IA | 19121 | Madison County | 1 | 3.69 |
| IA | 19153 | Polk County | 2 | 37.74 |
| IA | 19155 | Pottawattamie County | 2 | 2.69 |
| IA | 19181 | Warren County | 1 | 3.69 |
| ID | 16001 | Ada County | 1 | 15.95 |
| IL | 17031 | Cook County | 1 | 2.11 |
| IL | 17037 | DeKalb County | 1 | 12.79 |
| KY | 21107 | Hopkins County | 1 | 0.44 |
| KY | 21145 | McCracken County | 1 | 0.22 |
| MN | 27037 | Dakota County | 1 | 10.33 |
| MO | 29047 | Clay County | 1 | 13.52 |
| MO | 29165 | Platte County | 1 | 13.52 |
| MS | 28089 | Madison County | 1 | 16.58 |
| NC | 37027 | Caldwell County | 1 | 3.41 |
| NC | 37035 | Catawba County | 1 | 5.43 |
| NC | 37045 | Cleveland County | 1 | 0.38 |
| NC | 37161 | Rutherford County | 1 | 4.85 |
| NC | 37179 | Union County | 1 | 0.61 |
| ND | 38021 | Dickey County | 1 | 2.71 |
| NE | 31019 | Buffalo County | 1 | 0.36 |
| NE | 31055 | Douglas County | 1 | 21.45 |
| NE | 31153 | Sarpy County | 3 | 19.98 |
| NJ | 34017 | Hudson County | 2 | 0.97 |
| NJ | 34035 | Somerset County | 2 | 0.54 |
| NM | 35061 | Valencia County | 1 | 21.84 |
| NV | 32003 | Clark County | 3 | 2.57 |
| OH | 39017 | Butler County | 1 | 1.54 |
| OH | 39035 | Cuyahoga County | 1 | 0.97 |
| OH | 39049 | Franklin County | 4 | 37.29 |
| OH | 39089 | Licking County | 3 | 25.32 |
| OH | 39173 | Wood County | 1 | 21.5 |
| OR | 41013 | Crook County | 2 | 33.02 |
| OR | 41065 | Wasco County | 2 | 2.59 |
| OR | 41067 | Washington County | 2 | 0.39 |
| SC | 45003 | Aiken County | 1 | 3.61 |
| SC | 45015 | Berkeley County | 1 | 8.31 |
| TN | 47079 | Henry County | 1 | 0.09 |
| TN | 47125 | Montgomery County | 1 | 26.61 |
| TN | 47165 | Sumner County | 1 | 17.05 |
| TN | 47187 | Williamson County | 2 | 2.12 |
| TX | 48029 | Bexar County | 2 | 1.4 |
| TX | 48085 | Collin County | 2 | 0.98 |
| TX | 48201 | Harris County | 1 | 0.34 |
| TX | 48221 | Hood County | 1 | 1.77 |
| TX | 48331 | Milam County | 1 | 4.36 |
| TX | 48349 | Navarro County | 1 | 11.72 |
| TX | 48453 | Travis County | 2 | 0.75 |
| UT | 49049 | Utah County | 1 | 22.73 |
| VA | 51047 | Culpeper County | 1 | 1.3 |
| VA | 51069 | Frederick County | 1 | 0.27 |
| VA | 51660 | Harrisonburg city | 1 | 0.51 |
| VA | 51087 | Henrico County | 3 | 10.68 |
| VA | 51107 | Loudoun County | 21 | 30.44 |
| VA | 51117 | Mecklenburg County | 1 | 11.27 |
| VA | 51153 | Prince William County | 3 | 2.49 |
| WA | 53017 | Douglas County | 2 | 3.13 |
| WA | 53025 | Grant County | 6 | 22.42 |
| WA | 53053 | Pierce County | 1 | 1.85 |
| WA | 53067 | Thurston County | 1 | 0.01 |
| WI | 55027 | Dodge County | 1 | 18.26 |
| WY | 56021 | Laramie County | 4 | 20.58 |
