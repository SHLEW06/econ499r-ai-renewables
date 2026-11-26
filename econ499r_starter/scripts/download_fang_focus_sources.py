#!/usr/bin/env python3
"""Downloads for prompts/11_fang_focus.md (EXPERIMENTS.md section 15). Public files only.

Usage: download_fang_focus_sources.py <raw_dir> <date YYYY-MM-DD>

Each file lands in <raw_dir>/<source>/ with the download date in its name, and a line goes to SOURCES.md
(project root: file, URL, date, bytes, sha256). Existing files are not re-downloaded. A failed download is
reported and skipped (no partial file is kept).
"""
import hashlib, os, subprocess, sys

FILES = [
    # EIA-860 annual vintages 2018-2024 (2017 and 2025 already in data/raw/eia_forms/): storage, retirements, planned retirements
    *[("eia860", f"eia860{y}_dl{{d}}.zip", f"https://www.eia.gov/electricity/data/eia860/archive/xls/eia860{y}.zip") for y in range(2018, 2025)],
    # NOAA nClimDiv statewide Palmer Drought Severity Index, monthly
    ("noaa_pdsi", "climdiv-pdsist-v1.0.0-20261105_dl{d}.txt", "https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/climdiv-pdsist-v1.0.0-20261105"),
    # EIA natural gas price delivered to electric power consumers, by state, annual ($/Mcf)
    ("eia_ng", "NG_PRI_SUM_A_EPG0_PEU_DMCF_A_dl{d}.xls", "https://www.eia.gov/dnav/ng/xls/NG_PRI_SUM_A_EPG0_PEU_DMCF_A.xls"),
]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(raw, d):
    src = "SOURCES.md"
    if not os.path.exists(src):
        with open(src, "w") as f:
            f.write("# SOURCES\n\nOne line per raw download from prompt 11 on (earlier downloads: `data/receipts/`).\n\n| File | URL | Downloaded | Bytes | SHA-256 |\n|---|---|---|---|---|\n")
    for sub, name, url in FILES:
        os.makedirs(os.path.join(raw, sub), exist_ok=True)
        p = os.path.join(raw, sub, name.format(d=d))
        if os.path.exists(p):
            print("exists", p); continue
        r = subprocess.run(["curl", "-sSL", "--max-time", "300", "-A", "Mozilla/5.0", "-w", "%{http_code}", "-o", p + ".part", url], capture_output=True, text=True)
        code = r.stdout.strip()
        if code != "200" or not os.path.exists(p + ".part") or os.path.getsize(p + ".part") < 5000:
            print(f"FAILED {url}: http {code} {r.stderr.strip()[:120]}")
            if os.path.exists(p + ".part"):
                os.remove(p + ".part")
            continue
        os.rename(p + ".part", p)
        with open(src, "a") as f:
            f.write(f"| `{p}` | {url} | {d} | {os.path.getsize(p):,} | `{sha(p)}` |\n")
        print("ok", p, os.path.getsize(p))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
