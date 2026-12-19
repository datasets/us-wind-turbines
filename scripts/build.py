"""Build every utility-scale wind turbine in the United States, with location, capacity and size, from the
United States Wind Turbine Database (USWTDB; USGS, Lawrence Berkeley National Laboratory and American Clean Power),
plus a summary of turbines by the year their project came online.

Reads the CSV inside https://energy.usgs.gov/uswtdb/assets/data/uswtdbCSV.zip, renames the columns to plain names
and drops FAA tracking numbers and image metadata. Blank cells mean unknown.
Writes data/us-wind-turbines.csv and data/us-wind-turbines-by-year.csv. Standard library only.
Run: python3 scripts/build.py
"""
import collections
import csv
import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://energy.usgs.gov/uswtdb/assets/data/uswtdbCSV.zip"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COLS = [  # (output column, USWTDB column)
    ("case_id", "case_id"), ("eia_id", "eia_id"), ("state", "t_state"), ("county", "t_county"), ("county_fips", "t_fips"),
    ("project", "p_name"), ("project_year", "p_year"), ("project_turbines", "p_tnum"), ("project_capacity_mw", "p_cap"),
    ("manufacturer", "t_manu"), ("model", "t_model"), ("capacity_kw", "t_cap"), ("hub_height_m", "t_hh"),
    ("rotor_diameter_m", "t_rd"), ("rotor_swept_area_m2", "t_rsa"), ("total_height_m", "t_ttlh"), ("retrofit", "t_retrofit"),
    ("retrofit_year", "t_retro_yr"), ("offshore", "t_offshore"), ("attribute_confidence", "t_conf_atr"),
    ("location_confidence", "t_conf_loc"), ("longitude", "xlong"), ("latitude", "ylat"),
]


def clean(v):
    v = (v or "").strip()
    return "" if v in ("-9999", "NA") else v


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=300).read()))
    name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
    rows = list(csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8-sig")))
    assert rows and all(src in rows[0] for _, src in COLS), list(rows[0])
    out = [[clean(r[src]) for _, src in COLS] for r in rows]
    for o in out:  # booleans as true/false
        for i in (16, 18):
            o[i] = {"1": "true", "0": "false", "": ""}[o[i]]
    out.sort(key=lambda o: int(o[0]))
    assert len({o[0] for o in out}) == len(out)
    with open(ROOT / "data" / "us-wind-turbines.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([c for c, _ in COLS])
        w.writerows(out)
    by = collections.defaultdict(list)
    for o in out:
        if o[6]:
            by[int(o[6])].append(o)

    def mean(xs):
        xs = [float(x) for x in xs if x]
        return f"{sum(xs) / len(xs):.1f}" if xs else ""

    with open(ROOT / "data" / "us-wind-turbines-by-year.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "turbines", "capacity_mw", "mean_capacity_kw", "mean_hub_height_m", "mean_rotor_diameter_m", "offshore_turbines"])
        for y in sorted(by):
            xs = by[y]
            cap = sum(float(o[11]) for o in xs if o[11]) / 1000
            w.writerow([y, len(xs), f"{cap:.1f}", mean(o[11] for o in xs), mean(o[12] for o in xs), mean(o[13] for o in xs), sum(o[18] == "true" for o in xs)])
    print(f"{name}: {len(out)} turbines, project years {min(by)}..{max(by)}")


if __name__ == "__main__":
    main()
