# Comparing Healthcare Spending and Outcomes in the United States and China

DATASCI 350 final project by Andy Wang, Bobby Hu, Aidan Li, James Tsai and Kejun Lu.

**Research question:** How have healthcare expenditure and health outcomes evolved in the United States and China between 2000 and 2023, and how do the two countries compare?

## Reproduce the report

You need Docker. From an empty folder, run:

```bash
git clone https://github.com/andywad2023/datasci350-project.git
cd datasci350-project
docker build -t datasci350-project .
docker run --rm -v "$(pwd)/output:/project/output" datasci350-project
```

The first build downloads Ubuntu, Quarto and the Python packages, so it takes several minutes. The rendered report appears at `output/report.html`.

- `--rm` deletes the container after it exits. The image stays.
- `-v "$(pwd)/output:/project/output"` connects the `output` folder inside the container to an `output` folder on your computer, so the report is not lost when the container exits.

## What is in the repository

| Path | What it does |
|------|--------------|
| `scripts/pull_data.py` | Calls the World Bank API once and saves six indicators to `data/raw/` |
| `data/raw/` | The saved data snapshot: one raw JSON file and one tidy CSV per indicator |
| `report.qmd` | The Quarto report |
| `requirements.txt` | The Python packages, pinned to exact versions |
| `Dockerfile` | The recipe that builds the container and renders the report |
| `.dockerignore` | The list of files that stay out of the image |
| `.gitattributes` | Keeps Linux line endings, so scripts work inside the container |

## Data

The data come from the [World Bank World Development Indicators](https://data.worldbank.org/indicator) for the United States and China, 2000–2023:

| Indicator | Code | Saved as |
|-----------|------|----------|
| Current health expenditure per capita, PPP (current international $) | `SH.XPD.CHEX.PP.CD` | `health_expenditure_ppp` |
| Current health expenditure (% of GDP) | `SH.XPD.CHEX.GD.ZS` | `health_expenditure_gdp` |
| Life expectancy at birth (years) | `SP.DYN.LE00.IN` | `life_expectancy` |
| Under-five mortality (per 1,000 live births) | `SH.DYN.MORT` | `under_five_mortality` |
| Out-of-pocket expenditure (% of current health expenditure) | `SH.XPD.OOPC.CH.ZS` | `out_of_pocket` |
| Domestic general government health expenditure (% of current health expenditure) | `SH.XPD.GHED.CH.ZS` | `government_health_expenditure` |

The report reads only the committed snapshot in `data/raw/` and never calls the API, so it renders the same results on any machine, even without an internet connection. You do not need to run the pull script to reproduce the report.

To refresh the snapshot, run the script from the top folder of the repository with Python 3.11 or newer, then commit the new files:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/pull_data.py
```
