from pathlib import Path

import pandas as pd
import requests

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

INDICATORS = {
    "SH.XPD.CHEX.PC.CD": "health_exp_pc",
    "SH.XPD.GHED.CH.ZS": "gov_share",
    "SH.XPD.OOPC.CH.ZS": "oop_share",
    "SP.DYN.LE00.IN": "life_exp",
    "SH.DYN.MORT": "u5_mortality",
    "SH.MED.PHYS.ZS": "physicians_per_1000",
    "SH.STA.BRTC.ZS": "skilled_birth_pct",
    "NY.GDP.PCAP.PP.CD": "gdp_pc_ppp",
    "SE.SEC.ENRR": "sec_enrol",
}

frames = []
for code, name in INDICATORS.items():
    url = f"https://api.worldbank.org/v2/country/all/indicator/{code}"
    params = {"format": "json", "date": "2000:2023", "per_page": 20000}
    r = requests.get(url, params=params, timeout=60)
    r.raise_for_status()

    # Save the raw response exactly as the API sent it
    (RAW_DIR / f"{code.replace('.', '_')}.json").write_bytes(r.content)

    # Build the tidy table from the same response
    meta, rows = r.json()
    if meta["pages"] != 1:
        raise RuntimeError(f"{code}: {meta['pages']} pages, pagination needed")
    print(code, "rows:", len(rows))
    frames.append(pd.DataFrame({
        "iso3": [x["countryiso3code"] for x in rows],
        "country": [x["country"]["value"] for x in rows],
        "year": [int(x["date"]) for x in rows],
        name: [x["value"] for x in rows],
    }))

tidy = frames[0]
for df in frames[1:]:
    tidy = tidy.merge(df, on=["iso3", "country", "year"], how="outer")

tidy.to_csv(RAW_DIR / "health_wdi_2000_2023.csv", index=False)
print(tidy.shape)
print(tidy.isna().mean())
