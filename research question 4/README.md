# Research question 4: data

Has the life expectancy gap between countries with lower and higher GDP per capita narrowed since 2000?

This folder prepares the data for 2000–2023. Infant mortality provides a possible second health outcome; healthcare spending provides context. Analysis and report integration come next.

## Run

From the shared repository root, use the Python environment installed from its pinned `requirements.txt`:

```bash
python "research question 4/pull_data.py"
```

The script uses `requests` to save missing additional API replies, then reuses saved replies on later runs. It reads the team's three existing JSON files in `data/raw/` without changing them. With all five JSON inputs present, it runs offline. DuckDB joins the indicators to country metadata, builds the table, counts available values, and flags large annual changes.

## Data

`data/raw/country_year.csv` contains 5,208 rows: 217 economies × 24 years. Each row has a unique `iso3` and `year`. Regional aggregates are excluded. Missing values remain empty.

| Column | World Bank indicator | Unit |
|---|---|---|
| `gdp_pc_ppp` | `NY.GDP.PCAP.PP.CD` | Current international dollars per person, PPP |
| `life_exp` | `SP.DYN.LE00.IN` | Years at birth |
| `health_exp_pc` | `SH.XPD.CHEX.PC.CD` | Current US dollars per person |
| `infant_mortality` | `SP.DYN.IMRT.IN` | Infant deaths per 1,000 live births |

The first three indicators reuse the team snapshots from commit `adcdf17`; their original download times were not recorded. The additional raw responses are unchanged copies of the country metadata saved December 3, 2026 (UTC), and infant mortality saved December 5, 2026 (UTC). Their API endpoints are:

- `https://api.worldbank.org/v2/country?format=json&per_page=20000`
- `https://api.worldbank.org/v2/country/all/indicator/SP.DYN.IMRT.IN?format=json&per_page=20000&date=2000:2023`

`checks/coverage.csv` counts nonmissing observations by year. `checks/life_expectancy_review.csv` flags 32 annual lifespan changes exceeding five years in absolute value. These need review before analysis; the script keeps the reported values. Infant mortality differs from the team's under-five mortality indicator.

GDP and spending use different dollar units, and both are current-price measures. They should not be treated as interchangeable or inflation-adjusted trends. No GDP groups, missing-data sample, or final findings have been selected yet.

The shared Quarto report should read the saved CSV. Keep API calls outside report rendering. The final shared Docker build and offline report run still need testing after integration.

AI assistance: Codex helped revise the collection script, check the saved data, and write this README. 