# Receipt: FRED market and energy-price series

**Source:** Federal Reserve Bank of St. Louis, FRED. Each file is the CSV FRED serves at `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES_ID>`. The series come from Nasdaq (sector indexes, Clean Edge Green Energy, PHLX Semiconductor), EIA via FRED (Henry Hub), the Federal Reserve (industrial production) and BLS (CPI electricity).
**Downloaded:** 2026-12-02 (UTC time in `fred_download_log.csv`), during the investor-style audit, from the cloud workspace; files unchanged.
**Use:** descriptive market signals and the F13-G event study in prompt 13. Not a model variable in any earlier phase.
**Caveat:** confirm from Nasdaq's methodology pages whether each Nasdaq index is price or total return before comparing levels across sectors.

| File | FRED title | Coverage | Rows | SHA-256 |
|---|---|---|---:|---|
| `data/raw/markets/fred_NASDAQNQUSB.csv` | NASDAQ US Benchmark Index (NASDAQNQUSB) | 2011-05-16 to 2026-12-01 | 4,057 | `442fbadfdb94a0521b73d7a6e72560573f6210d5a5f3c2a08254c7c6c53de1bc` |
| `data/raw/markets/fred_NASDAQNQUSB10.csv` | Nasdaq US Benchmark Technology Index (NASDAQNQUSB10) | 2011-05-23 to 2026-12-01 | 4,052 | `9100e1a563ebc0322f3edd369a0a0fbb5379871b84cae28bfd8d3a6ace61915d` |
| `data/raw/markets/fred_NASDAQSOX.csv` | PHLX Semiconductor (NASDAQSOX) | 2004-09-02 to 2026-12-01 | 5,804 | `464c820b4483388225da7f6e5c4b34ccc4cb5dd5c887e1a019534902c23dd7aa` |
| `data/raw/markets/fred_NASDAQNQUSB10102010.csv` | Nasdaq US Benchmark Semiconductors Index (NASDAQNQUSB10102010) | 2011-06-06 to 2026-12-01 | 4,042 | `ce8d476213f4b7d623903fff9e6cd9af0fb6e38353aef039c234e4de6a8c25f4` |
| `data/raw/markets/fred_NASDAQNQUSB101010.csv` | Nasdaq US Benchmark Software and Computer Services Index (NASDAQNQUSB101010) | 2011-05-31 to 2026-12-01 | 4,046 | `8a4fe287fb01c79607eb53f913e06775830fd16f21a558662f1d7a05183b7fe9` |
| `data/raw/markets/fred_NASDAQNQUSB10101010.csv` | Nasdaq US Benchmark Computer Services Index (NASDAQNQUSB10101010) | 2011-06-06 to 2026-12-01 | 4,042 | `853da986c3f0a2fe96514db206122e524d53f5289985e0a0834b420214e5922b` |
| `data/raw/markets/fred_NASDAQNQUSB65.csv` | Nasdaq US Benchmark Utilities Index (NASDAQNQUSB65) | 2011-05-23 to 2026-12-01 | 4,052 | `32eda1c5fd3501dd233972e553737d993a64256744bd0ffa1fe2c4422352f8ae` |
| `data/raw/markets/fred_NASDAQNQUSB651010.csv` | Nasdaq US Benchmark Electricity Index (NASDAQNQUSB651010) | 2011-05-31 to 2026-12-01 | 4,046 | `fa877c57eec9368c81df6b3955e1a8c2a785b2b017ec08cab3b6ad4098a42ff7` |
| `data/raw/markets/fred_NASDAQNQUSB65101015.csv` | Nasdaq US Benchmark Conventional Electricity Index (NASDAQNQUSB65101015) | 2011-06-06 to 2026-12-01 | 4,042 | `78d4431bb52b35e125d0fd68b6bdf472e1ec5460a8cd85002ef4c1f3b02604c4` |
| `data/raw/markets/fred_NASDAQNQUSB65101010.csv` | Nasdaq US Benchmark Alternative Electricity Index (NASDAQNQUSB65101010) | 2016-09-19 to 2026-12-01 | 2,662 | `fcb648646ff20281df23f213d52b9f4ffb2f9cfe6c2d4a4338d0ffb7098403d6` |
| `data/raw/markets/fred_NASDAQNQUSB651020.csv` | Nasdaq US Benchmark Gas, Water and Multi-utilities Index (NASDAQNQUSB651020) | 2011-05-31 to 2026-12-01 | 4,046 | `6431d230bbb86acb5aaab71e8c637315507017e4b5c91f02d16ddc49b0f9c699` |
| `data/raw/markets/fred_NASDAQNQUSB65102020.csv` | Nasdaq US Benchmark Gas Distribution Index (NASDAQNQUSB65102020) | 2011-06-06 to 2026-12-01 | 4,042 | `9b89c7f9968be0c9c56b1e235bd2d405a837c46410d84cb5200bc9f10ba5a010` |
| `data/raw/markets/fred_NASDAQCELS.csv` | NASDAQ Clean Edge Green Energy (NASDAQCELS) | 2006-11-20 to 2026-12-01 | 5,227 | `094d2a59cf886b688e3eabe4bf106b65c382a0c25f58e0399f7db5ef62a60742` |
| `data/raw/markets/fred_NASDAQNQUSB60.csv` | Nasdaq US Benchmark Energy Index (NASDAQNQUSB60) | 2011-05-23 to 2026-12-01 | 4,052 | `45e8c230e52cf34a7edf34696643ffb751daad2a57b7803eb5f2aa20a36ee7f8` |
| `data/raw/markets/fred_NASDAQNQUSB601010.csv` | Nasdaq US Benchmark Oil, Gas and Coal Index (NASDAQNQUSB601010) | 2011-05-31 to 2026-12-01 | 4,046 | `92c8ba7568fc4b004a62e2905e7cfa989e6ff902527eaf1289bc354cd10f4ea4` |
| `data/raw/markets/fred_NASDAQNQUSB60101035.csv` | Nasdaq US Benchmark Pipelines Index (NASDAQNQUSB60101035) | 2011-06-06 to 2026-12-01 | 4,042 | `7e87826e69737eaea304c7e32efe9b00563d38b615587454ebd08ad9256984be` |
| `data/raw/markets/fred_NASDAQNQUSB60101040.csv` | Nasdaq US Benchmark Coal Index (NASDAQNQUSB60101040) | 2011-06-06 to 2026-12-01 | 4,042 | `950adc53f9ba051676453dccbc81d3112e2582e2f759a3719c7f870873936459` |
| `data/raw/markets/fred_NASDAQNQUSB60101030.csv` | Nasdaq US Benchmark Oil Equipment and Services Index (NASDAQNQUSB60101030) | 2011-06-06 to 2026-12-01 | 4,042 | `fc0b136ea57f30bbca868f5f12f2fd5e8c4b3768a0e304483cb3ff8333f7ea2f` |
| `data/raw/markets/fred_NASDAQNQUSB502020.csv` | Nasdaq US Benchmark Electronic and Electrical Equipment Index (NASDAQNQUSB502020) | 2011-05-31 to 2026-12-01 | 4,046 | `99bde463ee71fd97221485b0d4a8871338545dd6e72cde54df457577e049bad8` |
| `data/raw/markets/fred_NASDAQNQUSB50202010.csv` | Nasdaq US Benchmark Electrical Components Index (NASDAQNQUSB50202010) | 2020-09-22 to 2026-12-01 | 1,616 | `53508746c2ffd7bd46b5c917276811b4fc51e17125c6e8bd13d9445ec0bd23dd` |
| `data/raw/markets/fred_NASDAQNQUSB50204000.csv` | Nasdaq US Benchmark Machinery: Industrial Index (NASDAQNQUSB50204000) | 2011-06-06 to 2026-12-01 | 4,042 | `4b844b6c2714e6e2be66dc79054b6e930bd7943894d88a8a230a86bd72026089` |
| `data/raw/markets/fred_NASDAQNQUSB35102025.csv` | Nasdaq US Benchmark Infrastructure REITs Index (NASDAQNQUSB35102025) | 2020-09-22 to 2026-12-01 | 1,616 | `0ce45ef656bf91ab66bc59f87e94e036ad4423d41d45e960a33f1118a4c35e6e` |
| `data/raw/markets/fred_DHHNGSP.csv` | Henry Hub Natural Gas Spot Price (DHHNGSP) | 1997-01-07 to 2026-11-24 | 7,796 | `26a62640fd213f9fdfa53e1042789e12d0acc9723832091b77b820365ab84621` |
| `data/raw/markets/fred_IPG2211A2N.csv` | Industrial Production: Utilities: Electric and Gas Utilities (NAICS = 2211,2) (IPG2211A2N) | 1939-01-01 to 2026-10-01 | 1,054 | `9f345c0b0c57b77290caa511984e227274db8b7c98f95c904f8b7f346f6f264e` |
| `data/raw/markets/fred_CUSR0000SEHF01.csv` | Consumer Price Index for All Urban Consumers: Electricity in U.S. City Average (CUSR0000SEHF01) | 1952-01-01 to 2026-10-01 | 898 | `a8f95e898417d234aa4d70df8c04e0027e26614d95a31245b7f6df172493f191` |

`fred_download_log.csv` repeats this table with URLs and byte counts.

## Licensing and git (added 2026-12-02, prompt 13 preflight)
The Nasdaq series on FRED carry Nasdaq copyright notices on their FRED series pages. The raw files stay out of git: `data/raw/` is gitignored as a whole (`.gitignore`, "Raw data" block), which covers `data/raw/markets/`. Derived descriptive tables (rebased index paths, returns, loadings) are committed under `data/audit_2026-12-02/` and `results/`; they are not redistributions of the daily series.

## Price or total return (checked 2026-12-02, prompt 13 Part 2.7)
SHA-256 re-checked for all 25 files against `fred_download_log.csv`: 0 mismatches, so nothing was re-downloaded.

| Series | Return type | Evidence |
|---|---|---|
| All `NASDAQNQUSB*` files (US Benchmark and its sector indexes) | **Price return** | Nasdaq's NQUSB factsheet lists NQUSB = price return, NQUSBT = total return, NQUSBN = net total return ([FS_NQUSB.pdf](https://indexes.nasdaq.com/docs/FS_NQUSB.pdf)). FRED carries the total-return versions under separate IDs ending in `T` (e.g. [NASDAQNQUSBT](https://fred.stlouisfed.org/series/NASDAQNQUSBT), [NASDAQNQUSB10T](https://fred.stlouisfed.org/series/NASDAQNQUSB10T)) and net total return ending in `N`; none of our files has a suffix. |
| `NASDAQCELS` (Clean Edge Green Energy) | **Price return** | CELS is the price-return version; total return is CEXX (gross) and CELSN (net) ([Index_Versions_CELS.pdf](https://indexes.nasdaqomx.com/docs/Index_Versions_CELS.pdf)). |
| `NASDAQSOX` (PHLX Semiconductor) | **Price return** | SOX is price return; XSOX is gross total return ([Index_Versions_SOX.pdf](https://indexes.NASDAQomx.com/docs/Index_Versions_SOX.pdf)). |
| `DHHNGSP`, `IPG2211A2N`, `CUSR0000SEHF01` | Not equity indexes | Spot price ($/MMBtu), industrial production index, CPI. |

**Consequence:** every index return in F13-G excludes dividends. Utilities and pipelines pay higher dividends than technology, so price-return levels understate their total return over long windows; daily event-window returns are barely affected (no ex-dividend adjustment on a few days matters at the 0.01-0.1% level).

## Index levels kept local (added 2026-12-02, prompt 13b)
Files that hold Nasdaq index **levels or paths** are not committed. Two such files came with the Dec 2 audit and were moved out of git into the gitignored folder `data/local_only/` (they remain in the unpushed commits of branch `prompt13-final-tests`; `master` received the branch as one squash commit without them):

| File (old path) | Content | SHA-256 |
|---|---|---|
| `data/audit_2026-12-02/index_paths_monthly.csv` -> `data/local_only/index_paths_monthly.csv` | Month-end index levels, Nov 2022 = 100 | `1045744ca7822622e830559b81cf9002161aeb53cc4e49a6a17e8b85a90ebdb8` |
| `docs/2026-12-02/audit/explorer_data/market_paths.json` -> `data/local_only/market_paths.json` | The same paths for the audit explorer | `8c075c8bc82c88addf2347f70a7572b0a8cdf1baa02a1097b0654b4a37f1b668` |

A search of every committed file for Nasdaq series found no other index levels or paths. What stays in git is derived: event-day and abnormal returns, loadings, Chow tests, rolling loadings, and two-number percentage changes per series (`index_change.csv`, `physical_vs_market.*`).
