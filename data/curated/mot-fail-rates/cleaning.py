"""Clean GetFreeCarCheck's open MOT tables into three tidy tables.

Source: https://getfreecarcheck.co.uk/data (Open Government Licence v3.0). The
tables are model-level cuts of the DVSA's anonymised MOT tests and results for
Great Britain, 2022 to 2024: every normal class 4 test (cars, people carriers
and vans up to 3,000 kg), retests left out. Each file is also archived on
Zenodo with a DOI.

The only cleaning is dropping the `page` column (a link to each model's web
page) and turning the `ranked` flag into TRUE or FALSE.

Python dependencies: pandas, requests.
Install with: pip install pandas requests
"""

from __future__ import annotations

import io

import pandas as pd
import requests

BASE_URL = "https://getfreecarcheck.co.uk/downloads/"
HEADERS = {"User-Agent": "tidytuesday-cleaning (+https://github.com/rfordatascience/tidytuesday)"}


def fetch_csv(file_name: str) -> pd.DataFrame:
    """Download one of the source CSV files."""
    response = requests.get(BASE_URL + file_name, headers=HEADERS, timeout=120)
    response.raise_for_status()
    return pd.read_csv(io.StringIO(response.content.decode("utf-8")))


# First MOT (a test at age three): one row per model.
# DOI: https://doi.org/10.5281/zenodo.24358242
first_mot = fetch_csv("uk-first-mot-fail-rates-2022-2024.csv").drop(columns="page")
first_mot["ranked"] = first_mot["ranked"].map({"yes": "TRUE", "no": "FALSE"})

# Every MOT, one row per model and year of first registration with 1,000 or
# more tests. DOI: https://doi.org/10.5281/zenodo.24449105
model_years = fetch_csv("uk-mot-reliability-by-model-and-year-2022-2024.csv").drop(columns="page")

# What each model fails on: the MOT's areas and its ten most common DVSA
# reasons for rejection. DOI: https://doi.org/10.5281/zenodo.24449109
failures = fetch_csv("uk-mot-failures-by-model-2022-2024.csv").drop(columns="page")
failures["dvsa_reason_code"] = failures["dvsa_reason_code"].astype("Int64")
failures["dvsa_wording"] = failures["dvsa_wording"].str.strip()

first_mot.to_csv("first_mot.csv", index=False)
model_years.to_csv("model_years.csv", index=False)
failures.to_csv("failures.csv", index=False)
