import pandas as pd
import duckdb

prenatal = pd.read_csv("data/raw/prenatal_care_percentage.csv")
neonatal = pd.read_csv("data/raw/neonatal_mortality_rate.csv")
infant = pd.read_csv("data/raw/infant_mortality_rate.csv")
under_five = pd.read_csv("data/raw/under_five_mortality_rate.csv")

print("Prenatal:", prenatal.shape)
print("Neonatal:", neonatal.shape)
print("Infant:", infant.shape)
print("Under-five:", under_five.shape)

#missing values
print("\nMissing values:")
print("Prenatal:", prenatal.isna().sum())
print("Neonatal:", neonatal.isna().sum())
print("Infant:", infant.isna().sum())
print("Under-five:", under_five.isna().sum())

#duplicates
print("\nDuplicates:")
print("Prenatal:", prenatal.duplicated(["country_code", "year"]).sum())
print("Neonatal:", neonatal.duplicated(["country_code", "year"]).sum())
print("Infant:", infant.duplicated(["country_code", "year"]).sum())
print("Under-five:", under_five.duplicated(["country_code", "year"]).sum())

#merge
combined = duckdb.sql("""
    SELECT p.country_code, p.country, p.year,
        p.value AS prenatal_care,
        n.value AS neonatal_mortality,
        i.value AS infant_mortality,
        u.value AS under_five_mortality
    FROM prenatal AS p
    LEFT JOIN neonatal AS n
        ON p.country_code = n.country_code
        AND p.year = n.year
    LEFT JOIN infant AS i
        ON p.country_code = i.country_code
        AND p.year = i.year
    LEFT JOIN under_five AS u
        ON p.country_code = u.country_code
        AND p.year = u.year
    ORDER BY p.country, p.year
""").df()

print("\nCombined dataset:")
print(combined)

print("\nCombined shape:", combined.shape)

print("\nMissing values after merging:")
print(combined.isna().sum())

# save
from pathlib import Path

Path("data/processed").mkdir(parents=True, exist_ok=True)

combined.to_csv("data/processed/combined_data.csv", index=False)

print("\nCombined dataset saved successfully.")