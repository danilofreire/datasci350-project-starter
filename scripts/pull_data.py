"""Download six healthcare indicators from the World Bank API and save it to data/raw/.

Run this script once, from the top folder of the repository:

    python scripts/pull_data.py

It writes two files for each indicator into data/raw/:

  1. A raw .json file, exactly as the API sent it.
  2. A tidy .csv file, ready for your analysis.

Commit all files. The Quarto report reads the saved copy, never the live API.
"""

import json
from pathlib import Path

import pandas as pd
import requests

INDICATORS = {
    "SH.XPD.CHEX.PP.CD": "health_expenditure_ppp",
    "SH.XPD.CHEX.GD.ZS": "health_expenditure_gdp",
    "SP.DYN.LE00.IN": "life_expectancy",
    "SH.DYN.MORT": "under_five_mortality",
    "SH.XPD.OOPC.CH.ZS": "out_of_pocket",
    "SH.XPD.GHED.CH.ZS": "government_health_expenditure",
}

COUNTRIES = "USA;CHN"

YEARS = "2000:2023"

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

BASE_URL = "https://api.worldbank.org/v2"


def fetch_indicator(indicator: str, countries: str, years: str) -> list:
    """Ask the API for one indicator and return the parsed JSON response."""
    url = f"{BASE_URL}/country/{countries}/indicator/{indicator}"

    params = {
        "format": "json",
        "date": years,
        "per_page": 20000,
    }

    print(f"Requesting {url}")

    response = requests.get(url, params=params, timeout=60)

    response.raise_for_status()

    payload = response.json()

    if not isinstance(payload, list) or len(payload) < 2:
        raise RuntimeError(f"Unexpected response from the API: {payload}")

    return payload


def tidy(payload: list) -> pd.DataFrame:
    """Turn the nested API response into a flat table."""
    records = payload[1]

    if records is None:
        raise RuntimeError("The API returned no rows. Check your codes and years.")

    rows = [
        {
            "country_code": record["countryiso3code"],
            "country": record["country"]["value"],
            "indicator": record["indicator"]["id"],
            "year": int(record["date"]),
            "value": record["value"],
        }
        for record in records
    ]

    frame = pd.DataFrame(rows)

    frame = frame.dropna(subset=["value"])
    frame = frame.sort_values(["country", "year"]).reset_index(drop=True)

    if frame.empty:
        raise RuntimeError("The API has no values for these years. Try other years.")

    return frame


def check_years(frame: pd.DataFrame, years: str) -> None:
    """Stop the script if the table holds years you did not ask for."""
    parts = years.split(":")
    first = int(parts[0])
    last = int(parts[-1])

    if frame["year"].min() < first or frame["year"].max() > last:
        raise RuntimeError(
            f"You asked for {years}, but the API sent "
            f"{frame['year'].min()} to {frame['year'].max()}. Check YEARS."
        )


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for indicator, output_name in INDICATORS.items():

        print(f"\nCollecting {output_name}")

        payload = fetch_indicator(indicator, COUNTRIES, YEARS)

        frame = tidy(payload)
        check_years(frame, YEARS)

        json_path = RAW_DIR / f"{output_name}_raw.json"
        json_path.write_text(
            json.dumps(payload, indent=2),
            encoding="utf-8"
        )
        print(f"Saved the raw response to {json_path}")

        csv_path = RAW_DIR / f"{output_name}.csv"
        frame.to_csv(csv_path, index=False)
        print(f"Saved {len(frame)} tidy rows to {csv_path}")

        print("\nFirst few rows:")
        print(frame.head())

    print("\nNow commit all files in data/raw/ to your repository.")

if __name__ == "__main__":
    main()
