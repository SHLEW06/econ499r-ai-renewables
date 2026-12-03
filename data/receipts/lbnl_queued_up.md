# Receipt: LBNL Queued Up (2026 edition data file): NOT OBTAINED

**Attempted:** 2026-12-02, prompt 13 Part 2.5, by script (curl, browser user agent).
- `https://emp.lbl.gov/queues` → HTTP 403, Cloudflare page "Attention Required! | Cloudflare" (script access blocked).
- `https://emp.lbl.gov/publications/queued-2026-edition-characteristics` → HTTP 403 (same block).
- Guessed file path `https://emp.lbl.gov/sites/default/files/2026-07/queued_up_2026_data_file.xlsx` → HTTP 404.

**Not obtained.** No file was saved and `data/raw/lbnl_queued_up/` was not created. Licence (CC BY 4.0) would allow use once a person downloads the file in a browser.

**Effect on the tests (as the run sheet directs):** the queue outcomes (requests by fuel in MW and counts, withdrawals) are dropped from F13-C and F13-D. F13-C keeps planned MW (EIA-860M); F13-D keeps MW added (EIA-860M). F13-E drops queue requests. F13-G's lead-lag drops queue requests by fuel. The closest available stand-in is EIA-860M "new planned MW" (units first listed as planned in a month; see `f13_eia860m.md`), which covers projects much later in development than a queue request.
