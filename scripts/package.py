"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
CODE = F("code", "string", "IMF code: ISO 3166 alpha-3 for countries, G-codes for groups (G001 is the world), IMF, BIS, EZB (European Central Bank), BCE (BCEAO) and BEA (BEAC) for institutions.")
NAME = F("name", "string", "Country, institution or group (country names shortened from the IMF's formal names).")
TYPE = F("type", "string", "country, institution or group.", constraints={"enum": ["country", "institution", "group"]})
pkg = {
    "name": "gold-reserves-by-country",
    "title": "Official Gold Reserves by Country since 1950",
    "description": "Central banks and the IMF hold about 36,600 tonnes of gold, the most since 1975. Since 2015 Russia, China, Poland, India and Türkiye have added the most; Poland went from 100 tonnes to 550. Official gold holdings of every country and institution reporting to the IMF, for years since 1950 (coverage varies by holder), in tonnes. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "gold reserves by country", "central bank gold holdings", "official gold reserves tonnes", "countries buying gold",
        "IMF gold reserves data", "gold reserves since 1950", "China gold reserves", "Poland gold reserves",
        "Russia gold reserves", "US gold reserves", "world gold reserves", "monetary gold",
    ],
    "licenses": [{
        "name": "IMF-Copyright-and-Usage",
        "title": "IMF Copyright and Usage (Special Terms for Statistical Data): users may download, copy, create derivative works, publish and distribute IMF Data with attribution to the IMF; material transformations must be stated; the IMF terms apply to reusers, and commercial reuse needs IMF permission (copyright@imf.org)",
        "path": "https://www.imf.org/en/About/copyright-and-terms",
    }],
    "sources": [
        {"title": "International Monetary Fund, International Reserves and Foreign Currency Liquidity (IRFCL): official reserve assets, monetary gold, fine troy ounces, annual",
         "path": "https://data.imf.org/en/datasets/IMF.STA:IL"},
        {"title": "IMF SDMX API query used", "path": "https://api.imf.org/external/sdmx/2.1/data/IL/.RGV_REVS.FTO.A?startPeriod=1950&detail=dataonly"},
        {"title": "IMF Copyright and Usage", "path": "https://www.imf.org/en/About/copyright-and-terms"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
        "gate": {"resources": {"gold-reserves": {"key": ["code", "year"], "minRows": 9000}}},
    },
    "resources": [
        {"path": "data/gold-reserves.csv", "name": "gold-reserves", "title": "Official gold holdings by country, institution and group, per year since 1950",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [CODE, NAME, TYPE,
             F("year", "integer", "Year (end of year)."),
             F("tonnes", "number", "Official gold holdings in metric tonnes, 3 decimals (troy ounces x 31.1034768 g)."),
             F("troy_ounces", "integer", "Official gold holdings in fine troy ounces, as reported to the IMF, rounded to whole ounces."),
         ], "primaryKey": ["code", "year"]}},
        {"path": "data/gold-reserves-latest.csv", "name": "gold-reserves-latest", "title": "Latest gold holdings by country and institution, and change since 2015",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [CODE, NAME, TYPE,
             F("latest_year", "integer", "Latest year the IMF has a figure for (not always the current year: Russia's latest is 2024)."),
             F("tonnes", "number", "Holdings in tonnes in the latest year."),
             F("tonnes_2015", "number", "Holdings in tonnes in 2015; blank if not reported."),
             F("change_since_2015", "number", "Latest holdings minus 2015 holdings, tonnes."),
         ], "primaryKey": ["code"]}},
    ],
    "views": [
        {
            "name": "biggest-buyers-since-2015",
            "title": "Russia, China and Poland have added the most gold to their reserves since 2015",
            "description": "Change in official gold holdings from 2015 to 2025, tonnes, for the 12 countries that added at least 80 tonnes (Russia to 2024, its latest figure). Russia added 920 tonnes, China 540 and Poland 450, more than five times what it held in 2015.",
            "resourceName": "gold-reserves-latest",
            "specType": "plot",
            "spec": {
                "height": 380, "marginLeft": 90,
                "x": {"grid": True, "label": "Tonnes of gold added since 2015"},
                "y": {"label": None},
                "marks": [{"type": "barX", "x": "change_since_2015", "y": "name", "fill": "#111827", "sort": "change_since_2015",
                           "filter": [{"field": "type", "eq": "country"}, {"field": "change_since_2015", "gte": 80}]}],
            },
        },
        {
            "name": "world-official-gold",
            "title": "Central banks and the IMF hold more gold than at any time since 1975",
            "description": "Official gold holdings of all countries and international institutions, tonnes, each year since 1950. They peaked at 38,300 tonnes in 1965, fell to 30,000 in 2008 and have risen to 36,600 in 2025.",
            "resourceName": "gold-reserves",
            "specType": "plot",
            "spec": {
                "height": 340, "marginLeft": 60,
                "x": {"tickFormat": "d", "label": None},
                "y": {"grid": True, "label": "Tonnes of gold", "domain": [25000, 40000]},
                "marks": [{"type": "line", "x": "year", "y": "tonnes", "stroke": "#111827", "filter": [{"field": "code", "eq": "G001"}]}],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
