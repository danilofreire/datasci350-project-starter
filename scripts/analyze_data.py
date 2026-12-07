import pandas as pd
import duckdb

#load cleaned dataset
combined = pd.read_csv("data/processed/combined_data.csv")

# calculate average prenatal care and mortality rates by country
country_summary = duckdb.sql("""
    SELECT country,
        COUNT(*) AS observations,
        ROUND(AVG(prenatal_care), 2) AS mean_prenatal,
        ROUND(AVG(neonatal_mortality), 2) AS mean_neonatal,
        ROUND(AVG(infant_mortality), 2) AS mean_infant,
        ROUND(AVG(under_five_mortality), 2) AS mean_under_five
    FROM combined
    GROUP BY country
    ORDER BY country
""").df()

print(country_summary.to_string(index=False))

# calculate descriptive statistics
print("\nDescriptive statistics:")

print(combined[
    ["prenatal_care",
     "neonatal_mortality",
     "infant_mortality",
     "under_five_mortality"]
].describe().round(2))

# calculate correlation between prenatal care and mortality
correlations = combined[
    ["prenatal_care",
     "neonatal_mortality",
     "infant_mortality",
     "under_five_mortality"]
].corr()

print("\nCorrelation with prenatal care:")
print(correlations["prenatal_care"].round(3))