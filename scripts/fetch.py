"""Download official gold reserves (IMF International Reserves and Foreign Currency Liquidity, IRFCL) and the
IMF country code list into archive/.

- archive/gold-annual.csv: SDMX-CSV of indicator RGV_REVS (official reserve assets: monetary gold), unit FTO (fine
  troy ounces), annual, from 1950.
- archive/country-names.csv: code and English name from the IMF codelist CL_COUNTRY (the XML itself carries a
  new timestamp on every request, so only the names are kept).
Rewrites nothing when unchanged. Fails loudly on an HTTP error or unexpected response.

    python3 scripts/fetch.py
"""
import csv, hashlib, io, json, pathlib, urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.imf.org/external/sdmx/2.1/"
FILES = {
    "gold-annual.csv": (API + "data/IL/.RGV_REVS.FTO.A?startPeriod=1950&detail=dataonly", "application/vnd.sdmx.data+csv;version=1.0.0"),
    "country-names.csv": (API + "codelist/IMF/CL_COUNTRY/latest", "application/xml"),
}


def names_csv(xml):
    S = "{http://www.sdmx.org/resources/sdmxml/schemas/v2_1/structure}"
    C = "{http://www.sdmx.org/resources/sdmxml/schemas/v2_1/common}"
    L = "{http://www.w3.org/XML/1998/namespace}lang"
    rows = []
    for code in ET.fromstring(xml).iter(S + "Code"):
        en = [n.text for n in code.findall(C + "Name") if n.get(L) == "en"]
        rows.append((code.get("id"), en[0] if en else ""))
    if len(rows) < 200:
        raise SystemExit("country codelist: too few codes")
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["code", "name"])
    w.writerows(sorted(rows))
    return out.getvalue().encode("utf-8")


def main():
    src = ROOT / "archive" / "sources.json"
    sources = json.loads(src.read_text()) if src.exists() else {}
    for name, (url, accept) in FILES.items():
        req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "datahub.io data bot"})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
        if name == "gold-annual.csv" and (not body.startswith(b"DATAFLOW,COUNTRY,INDICATOR,UNIT") or body.count(b"\n") < 8000):
            raise SystemExit(f"{name}: unexpected response")
        if name == "country-names.csv":
            body = names_csv(body)
        sha = hashlib.sha256(body).hexdigest()
        if sources.get(name, {}).get("sha256") != sha:
            (ROOT / "archive" / name).write_bytes(body)
            sources[name] = {"url": url, "sha256": sha}
            print("fetched", name)
    src.write_text(json.dumps(sources, indent=2) + "\n")


if __name__ == "__main__":
    main()
