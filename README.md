The United States has the largest gold reserves in the world, 8,134 tonnes at the end of 2025, more than twice as much as Germany, which comes next. This dataset has the official gold holdings of every country and international institution that reports to the IMF, for years since 1950 (coverage varies by holder), in tonnes and troy ounces. Central banks and the IMF hold about 36,600 tonnes between them, the most since 1975.

## The ten countries with the most gold

| Country | Tonnes, end of 2025 | Change since 2015 |
|---|---|---|
| United States | 8,134 | 0 |
| Germany | 3,350 | −31 |
| Italy | 2,452 | 0 |
| France | 2,437 | +1 |
| Russia | 2,333 | +918 |
| China | 2,306 | +544 |
| Switzerland | 1,040 | 0 |
| India | 880 | +323 |
| Japan | 846 | +81 |
| Türkiye | 811 | +296 |

Russia's figure is for the end of 2024, its latest. The IMF itself holds 2,814 tonnes.

## What stands out

- **The most official gold since 1975.** Official holdings peaked at 38,300 tonnes in 1965, fell to 30,000 in 2008 and have risen since, to 36,600 in 2025.
- **The buyers since 2015.** Russia added 920 tonnes (to 2024, its latest figure), China 540, Poland 450, India 320 and Türkiye 300. Poland's 550 tonnes are more than five times its 2015 holdings.
- **The United States still holds the most,** 8,100 tonnes, unchanged in years, ahead of Germany (3,400), the IMF (2,800), Italy (2,500), France (2,400), Russia (2,300) and China (2,300).

## Stories from this data

- [Why is Poland buying so much gold?](https://datahub.io/blog/poland-gold): Poland's central bank had about 100 tonnes of gold in 2017. It now has 700, more than the European Central Bank, and since 2023 no country has reported buying more.

## Data

- `data/gold-reserves.csv`: one row per country, institution or group and year since 1950: tonnes and fine troy ounces. Groups include the world (G001), advanced and emerging economies, the euro area and regions; institutions are the IMF, the Bank for International Settlements, the European Central Bank and two African regional central banks.
- `data/gold-reserves-latest.csv`: one row per country and institution: latest year with a figure, holdings then and in 2015, and the change.

## Caveats

- **Latest years differ.** The IMF has no 2025 figure for some holders: Russia's latest is 2024, Venezuela's 2017 and Iran's 1995. The latest table gives the year.
- **Reported holdings only.** These are monetary gold in official reserves as central banks report them; gold held by other state bodies is not counted, and some buying may go unreported.
- **Countries as they were.** Codes follow the IMF: former countries (Czechoslovakia, Yugoslavia, North and South Yemen, the Netherlands Antilles) stop when they dissolved, and Germany before 1990 is West Germany. Names are shortened from the IMF's formal names.
- **World and group totals are the IMF's,** so they include holders not listed separately; do not add groups together. The IMF carries forward the last figure of holders that have not reported (Russia, Lebanon and 13 others, about 2,700 tonnes, at their 2024 level in the 2025 world total).

## Source and licence

International Monetary Fund, [International Liquidity (IL)](https://data.imf.org/en/datasets/IMF.STA:IL): gold reserves (volume), in fine troy ounces, annual, from the IMF SDMX API, retrieved 18 December 2026; the response and the IMF's country names are archived in `archive/`.

IMF [Copyright and Usage](https://www.imf.org/en/About/copyright-and-terms), Special Terms for Statistical Data (archived in `archive/`): "Users may download, extract, copy, create derivative works, publish, distribute, and use Data obtained from IMF Sites subject to these conditions: Distributed or reproduced Data must appear accurately with attribution to the IMF as the source ... If material transformation occurs, it must be stated explicitly along with the required source citation." Credit: "Source: International Monetary Fund, International Liquidity (IL), https://data.imf.org/en/datasets/IMF.STA:IL".

Changes made here: troy ounces converted to tonnes (1 troy ounce = 31.1034768 g) and rounded to whole ounces, country names shortened, an IMF total with no name in its codelist (GX010, which equals the world less the IMF and BIS) left out, and the latest-figure table and changes since 2015 computed. The IMF has not endorsed these changes. The IMF's terms apply to anyone who reuses this data, and commercial reuse needs the IMF's permission (copyright@imf.org).

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 8th of each month, re-downloads the series from the IMF API, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the charts are updated.
