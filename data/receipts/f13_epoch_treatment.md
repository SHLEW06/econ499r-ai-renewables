# Receipt: F13-E treatment dates (first large AI campus by state)

**Written 2026-12-02, before any F13-E model ran.** Built by `econ499r_starter/scripts/build_f13_epoch_treatment.py data/raw data` → `data/f13_epoch_treatment.csv`, `data/f13_epoch_campuses.csv`.

- **Source:** Epoch AI, "AI data centers" (CC BY 4.0), files `data/raw/epoch/data_centers.csv` (SHA-256 `cc66e9295c6ec2bada6a1928fda19da59a600b0ce14b8df40caaab7a9efbafed`) and `data/raw/epoch/data_center_timelines.csv` (SHA-256 `b0b74fdf6b4d24737565c4c7aa339f808bd044eb5584346f72c4a9378f723a46`), downloaded 2026-11-04 (`data/receipts/epoch.md`). Epoch covers the largest AI campuses only (about 45% of global AI compute by its own estimate), so many large conventional and colocation campuses are absent.
- **Rule:** a state's treatment year is the calendar year of the earliest timeline date at which any Epoch campus in that state reports facility power ≥ 100 MW. States with no such date (through Epoch's dated projections) are never treated.
- **State of each campus:** two-letter code at the end of the address (63 campuses); otherwise a full state name in the address (MS ×2, NE, NJ); otherwise the place in the campus name, hand-coded (Google Mesa AZ, Google Kansas City East MO, AWS New Albany OH, Google Storey County NV, Stream Phoenix AZ, OpenAI Stargate Michigan MI / Milam TX / New Mexico NM / Wisconsin WI). Not determined: Anthropic Barber Lake (no address), left out.
- **Why not PNNL or utility filings:** the PNNL atlas has locations but no opening dates; utility filings exist for Georgia only (`data/raw/georgia/`). County or utility treatment is not built: the outcomes (generation, MW added) are used at state level, and Epoch has 77 U.S. campuses, too few for a county design.
- **Window:** outcomes end in 2025, so only the 2023, 2024 and 2025 cohorts have post-treatment years. Cohorts dated 2026 or later are not treated inside the window.

| State | First year ≥ 100 MW | Campus | Date | Power (MW) |
|---|---|---|---|---|
| IA | 2023 | Microsoft Project Osmium | 2023-06-30 | 114 |
| NV | 2023 | Google Storey County | 2023-08-30 | 107 |
| VA | 2024 | Google Bristow | 2024-04-29 | 104 |
| NE | 2024 | Google Papillion | 2024-08-03 | 284 |
| TN | 2024 | Colossus 1 | 2024-09-02 | 181 |
| OH | 2024 | Google New Albany | 2024-09-13 | 173 |
| OR | 2024 | Meta-QTS Hillsboro 2 | 2024-11-08 | 243 |
| AZ | 2025 | Microsoft Goodyear | 2025-01-16 | 105 |
| IN | 2025 | Anthropic-Amazon New Carlisle | 2025-06-23 | 478 |
| MS | 2025 | Amazon Madison Mega Site | 2025-06-23 | 341 |
| TX | 2025 | OpenAI Stargate Abilene | 2025-09-26 | 144 |
| GA | 2025 | Microsoft Fairwater Atlanta | 2025-10-14 | 433 |
| UT | 2025 | Meta Eagle Mountain | 2025-12-07 | 179 |
| PA | 2026 | AWS Berwick | 2026-01-07 | 102 |
| NM | 2026 | Meta Los Lunas | 2026-03-01 | 114 |
| AL | 2026 | Meta Huntsville | 2026-03-04 | 105 |
| WI | 2026 | Microsoft Fairwater Wisconsin | 2026-04-16 | 442 |
| ID | 2026 | Meta Kuna | 2026-06-01 | 198 |
| MN | 2026 | Meta Rosemount | 2026-06-19 | 241 |
| WY | 2026 | Meta Cheyenne | 2026-07-25 | 182 |
| MO | 2026 | Google Kansas City East | 2026-08-01 | 126 |
| OK | 2026 | Google Pryor (North) | 2026-09-06 | 442 |
| NY | 2026 | Anthropic Lake Mariner | 2026-10-31 | 245 |
| SC | 2026 | Meta Aiken | 2026-11-05 | 168 |
| ND | 2026 | CoreWeave Ellendale ND | 2026-12-31 | 114 |
| LA | 2028 | Meta Hyperion | 2028-01-01 | 2203 |
| MI | 2028 | OpenAI Stargate Michigan | 2028-12-31 | 1383 |
