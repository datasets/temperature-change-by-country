"""Build data/*.csv from archive/temperature-change.zip (FAOSTAT "Temperature change on land").
    python3 scripts/build.py        (standard library only)

countries.csv          one row per country or territory and meteorological year (December to November)
countries-monthly.csv  the same places by calendar month
regions.csv            world, continents, subregions, country groups and combined areas, yearly
former-states.csv      countries that no longer exist, yearly
summary.csv            one row per country or territory: latest year, latest ten years, hottest year

scripts/areas.csv says which kind each FAO area is, so a new or renamed area stops the build until
someone classes it. Also stops if columns, units or labels change, a key repeats, a year is missing, or a
yearly figure strays from the mean of its twelve months.
"""
import csv, io, pathlib, statistics, zipfile
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["Area Code", "Area Code (M49)", "Area", "Months Code", "Months", "Element Code", "Element",
          "Year Code", "Year", "Unit", "Value", "Flag"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
SEASONS = {"Dec–Jan–Feb", "Mar–Apr–May", "Jun–Jul–Aug", "Sep–Oct–Nov"}
YEAR = "Meteorological year"
FIRST = 1961
MIN_DECADE = 8  # years with data needed in the latest ten for an average


def stop(msg):
    raise SystemExit(f"build: {msg}")


def fmt(v):
    return "" if v is None else f"{v:.3f}"


with open(ROOT / "scripts" / "areas.csv", newline="", encoding="utf-8") as f:
    areas = {int(r["fao_code"]): r for r in csv.DictReader(f)}

yearly, monthly = defaultdict(dict), defaultdict(dict)  # area -> year -> value; area -> (year, month) -> value
seen = set()
with zipfile.ZipFile(ROOT / "archive" / "temperature-change.zip") as z:
    names = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
    if len(names) != 1:
        stop(f"expected one data file in the zip, found {names}")
    reader = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding="utf-8", newline=""))
    head = next(reader)
    if head != HEADER:
        stop(f"columns changed: {head}")
    for r in reader:
        r = dict(zip(HEADER, r))
        if r["Element"] == "Standard Deviation":
            continue
        if r["Element"] != "Temperature change" or r["Unit"] != "°C":
            stop(f"unexpected element or unit: {r}")
        a, y, m = int(r["Area Code"]), int(r["Year"]), r["Months"]
        if a not in areas or areas[a]["name"] != r["Area"] or areas[a]["m49"] != r["Area Code (M49)"].strip("'"):
            stop(f"area not in scripts/areas.csv or renamed: {a} {r['Area']}")
        if (a, y, m) in seen:
            stop(f"repeated key {r['Area']} {y} {m}")
        seen.add((a, y, m))
        v = float(r["Value"]) if r["Value"] else None
        if v is None and r["Flag"] not in ("O", "L"):
            stop(f"blank without a missing-value flag: {r}")
        if v is not None and not -15 < v < 15:
            stop(f"implausible value: {r}")
        if m == YEAR:
            yearly[a][y] = v
        elif m in MONTHS:
            monthly[a][y, MONTHS.index(m) + 1] = v
        elif m not in SEASONS:
            stop(f"unexpected period {m!r}")
if set(yearly) != set(areas):
    stop(f"areas gone from the file: {[areas[a]['name'] for a in set(areas) - set(yearly)]}")

world = next(a for a in areas if areas[a]["kind"] == "world")
last = max(yearly[world])
if [y for y in sorted(yearly[world]) if yearly[world][y] is not None] != list(range(FIRST, last + 1)):
    stop("the world series has gaps")


def months_in(a, y):
    """Months with a value in the meteorological year (December of the year before to November).
    December 1960 is not in the file, so 1961 counts eleven at most."""
    return sum(monthly[a].get(k) is not None for k in [(y - 1, 12)] + [(y, m) for m in range(1, 12)])


n_checked = 0
for a in yearly:
    for y, v in yearly[a].items():
        if v is None or y == FIRST or months_in(a, y) < 12:
            continue
        mean = statistics.mean([monthly[a][y - 1, 12]] + [monthly[a][y, m] for m in range(1, 12)])
        # FAO averages regions before the months, so they can differ slightly where countries drop in and out
        if abs(v - mean) > (0.005 if areas[a]["kind"] in ("country", "former") else 0.1):
            stop(f"{areas[a]['name']} {y}: yearly {v} against {mean:.3f} from its months")
        n_checked += 1

by_kind = defaultdict(list)
for a in sorted(areas, key=lambda a: areas[a]["name"]):
    by_kind[areas[a]["kind"]].append(a)
countries, former = by_kind["country"], by_kind["former"]


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("countries.csv", ["country", "iso3", "m49", "un_member", "year", "temperature_change", "months_with_data"],
      [[areas[a]["name"], areas[a]["iso3"], areas[a]["m49"], areas[a]["un_member"], y, fmt(yearly[a][y]), months_in(a, y)]
       for a in countries for y in sorted(yearly[a])])
write("countries-monthly.csv", ["country", "month", "temperature_change"],
      [[areas[a]["name"], f"{y}-{m:02d}", fmt(monthly[a][y, m])]
       for a in countries for y, m in sorted(monthly[a])])
write("regions.csv", ["region", "region_type", "m49", "year", "temperature_change"],
      [[areas[a]["name"], k, areas[a]["m49"], y, fmt(yearly[a][y])]
       for k in ("world", "continent", "subregion", "country group", "combined area")
       for a in by_kind[k] for y in sorted(yearly[a])])
write("former-states.csv", ["former_state", "m49", "year", "temperature_change"],
      [[areas[a]["name"], areas[a]["m49"], y, fmt(yearly[a][y])] for a in former for y in sorted(yearly[a])])

summary = []
for a in countries:
    v = {y: x for y, x in yearly[a].items() if x is not None}
    recent = [v[y] for y in range(last - 9, last + 1) if y in v]
    top = max(v.values())
    if sum(x == top for x in v.values()) > 1:
        stop(f"{areas[a]['name']}: tie for hottest year")
    summary.append([areas[a]["name"], areas[a]["iso3"], areas[a]["m49"], areas[a]["un_member"], min(v), max(v), len(v),
                    fmt(v.get(last)), fmt(statistics.mean(recent) if len(recent) >= MIN_DECADE else None), len(recent),
                    next(y for y in v if v[y] == top), fmt(top)])
write("summary.csv", ["country", "iso3", "m49", "un_member", "first_year", "last_year", "years_with_data",
                      "latest_year_change", "latest_ten_year_change", "years_in_ten", "hottest_year", "hottest_year_change"], summary)
print(f"{len(countries)} countries and territories, {FIRST}-{last}; {n_checked} yearly figures match their months")
