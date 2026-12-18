"""Build data/*.csv from the IMF files in archive/.

- gold-reserves.csv: official gold holdings per country, institution or group and year, in tonnes and fine
  troy ounces (1 fine troy ounce = 31.1034768 g).
- gold-reserves-latest.csv: one row per country or institution with its latest reported year, holdings then,
  in 2015 and the change since 2015.
GX010, a total the IMF codelist does not name, is left out. Country names are shortened (see SHORT); the
IMF code is kept.

    python3 scripts/build.py
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRAMS_PER_OZ = 31.1034768
INSTITUTIONS = {
    "IMF": "International Monetary Fund", "BIS": "Bank for International Settlements", "EZB": "European Central Bank",
    "BCE": "Central Bank of West African States (BCEAO)", "BEA": "Bank of Central African States (BEAC)",
}
SKIP = {"GX010"}
# The IMF's formal names ("Poland, Republic of") are shortened to the part before the comma, with these exceptions.
SHORT = {
    "KOR": "South Korea", "PRK": "North Korea", "HKG": "Hong Kong", "MAC": "Macao", "TWN": "Taiwan",
    "RUS": "Russia", "COD": "DR Congo", "COG": "Republic of the Congo", "YMD": "South Yemen (former)",
    "YUG": "Yugoslavia (former)", "CSK": "Czechoslovakia (former)", "SUN": "Soviet Union (former)",
    "YEM": "Yemen", "YAR": "North Yemen (former)", "ANT": "Netherlands Antilles (former)", "SYR": "Syria",
    "LAO": "Laos", "CZE": "Czechia",
}


def main():
    names = {r["code"]: r["name"] for r in csv.DictReader(open(ROOT / "archive" / "country-names.csv"))}
    rows = []
    for r in csv.DictReader(open(ROOT / "archive" / "gold-annual.csv", encoding="utf-8-sig")):
        assert (r["INDICATOR"], r["UNIT"], r["FREQUENCY"]) == ("RGV_REVS", "FTO", "A"), r
        code = r["COUNTRY"]
        if code in SKIP or r["OBS_VALUE"].strip() == "":
            continue
        if code in INSTITUTIONS:
            kind, name = "institution", INSTITUTIONS[code]
        elif code.startswith("G") and len(code) == 4 and code[1:].isdigit():
            kind, name = "group", names[code]
        else:
            kind, name = "country", SHORT.get(code, re.sub(r",\s.*$", "", names[code]))
        oz = float(r["OBS_VALUE"])
        rows.append({"code": code, "name": name, "type": kind, "year": int(r["TIME_PERIOD"]),
                     "tonnes": round(oz * GRAMS_PER_OZ / 1e6, 3), "troy_ounces": round(oz)})
    rows.sort(key=lambda r: ({"group": 0, "institution": 1, "country": 2}[r["type"]], r["name"], r["year"]))
    keys = [(r["code"], r["year"]) for r in rows]
    assert len(set(keys)) == len(keys)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "gold-reserves.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    by = {}
    for r in rows:
        if r["type"] != "group":
            by.setdefault(r["code"], {})[r["year"]] = r
    latest = []
    for code, ys in by.items():
        last = ys[max(ys)]
        t2015 = ys[2015]["tonnes"] if 2015 in ys else ""
        latest.append({"code": code, "name": last["name"], "type": last["type"], "latest_year": last["year"],
                       "tonnes": last["tonnes"], "tonnes_2015": t2015,
                       "change_since_2015": round(last["tonnes"] - t2015, 3) if t2015 != "" else ""})
    latest.sort(key=lambda r: -r["tonnes"])
    with open(ROOT / "data" / "gold-reserves-latest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(latest[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(latest)
    print(len(rows), "rows;", len(latest), "holders")


if __name__ == "__main__":
    main()
