# Fact check: gold-reserves-by-country

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views` (titles, descriptions, the 80-tonne cut-off).

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/gold-annual.csv` (OBS_VALUE in fine troy ounces; tonnes = oz x 31.1034768 / 1e6): G001 (world) 2025 about 36,582 t, 1965 about 38,347 t (the maximum), 2008 about 30,003 t; no year from 1976 to 2024 reaches the 2025 level. RUS latest year 2024 (2,333 t; 2015 1,415 t); CHN 2025 2,306 t (2015 1,762); POL 2025 550 t (2015 103); IND 880 (558); TUR 811 (516); USA 8,134.

Claims not in the data: the licence terms (archived IMF Copyright and Usage page); Germany before 1991 being West Germany (IMF country coverage).
