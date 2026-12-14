# US state minimum wages, 1974-2027
#
# Two sources, appended:
# - 1974-2022: Vaghul, Kavya, and Ben Zipperer. 2016. "Historical State and
#   Sub-state Minimum Wage Data." Washington Center for Equitable Growth Working
#   Paper. https://github.com/benzipperer/historicalminwage (release v1.4.0,
#   data through Dec. 31, 2022; CC0 1.0).
# - 2023-2027: "Historical state minimum wages, extended to 2027" (Hiring Cost
#   Atlas, LeadChange Group; CC BY 4.0), https://doi.org/10.5281/zenodo.24844325.
#   Same columns and the same rule as the upstream state panels; every row names
#   its agency, the official page and the day it was read. Rates as of
#   2026-12-04; rows in the future are rates scheduled in law or announced.
#
# The upstream rule, kept here: a state's minimum on a day is the higher of the
# state rate and the federal one; a year's minimum, average and maximum are
# taken over its days. One general rate per state (no tipped, youth, small
# employer or city rates in the annual table).

import io
import zipfile

import pandas as pd
import requests

UPSTREAM_ZIP = (
    "https://github.com/benzipperer/historicalminwage/releases/download/"
    "v1.4.0/mw_state_excel.zip"
)
EXTENSION = "https://zenodo.org/records/24844326/files/{}?download=1"


def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.content


# Upstream (1974-2022) ---------------------------------------------------------
with zipfile.ZipFile(io.BytesIO(get(UPSTREAM_ZIP))) as z:
    up_annual = pd.read_excel(z.open("mw_state_annual.xlsx"))
    up_changes = pd.read_excel(z.open("mw_state_changes.xlsx"))

# Extension (2023-2027); the first line of each CSV is a citation comment.
ext_annual = pd.read_csv(
    io.BytesIO(get(EXTENSION.format("minimum-wage-series-annual.csv"))),
    comment="#",
)
ext_changes = pd.read_csv(
    io.BytesIO(get(EXTENSION.format("minimum-wage-series-changes.csv"))),
    comment="#",
)

# Annual panel -----------------------------------------------------------------
annual_names = {
    "Year": "year",
    "Name": "state",
    "State Abbreviation": "state_abb",
    "State FIPS Code": "state_fips",
    "Annual Federal Minimum": "federal_minimum",
    "Annual Federal Average": "federal_average",
    "Annual Federal Maximum": "federal_maximum",
    "Annual State Minimum": "state_minimum",
    "Annual State Average": "state_average",
    "Annual State Maximum": "state_maximum",
}
up_a = up_annual.rename(columns=annual_names)[list(annual_names.values())]
up_a["data_source"] = "Vaghul and Zipperer (2016)"
up_a["rate_status"] = pd.NA
up_a["source_agency"] = pd.NA
up_a["source_url"] = pd.NA

ext_a = ext_annual.rename(
    columns={
        **annual_names,
        "Rate Status": "rate_status",
        "Source Agency": "source_agency",
        "Source URL": "source_url",
    }
)
ext_a["data_source"] = "Hiring Cost Atlas extension"
cols_a = list(annual_names.values()) + [
    "data_source",
    "rate_status",
    "source_agency",
    "source_url",
]
state_minimum_wage = (
    pd.concat([up_a[cols_a], ext_a[cols_a]], ignore_index=True)
    .sort_values(["state", "year"])
    .reset_index(drop=True)
)
state_minimum_wage["year"] = state_minimum_wage["year"].astype(int)
state_minimum_wage["state_fips"] = state_minimum_wage["state_fips"].astype(int)
num = [c for c in cols_a if c.startswith(("federal_", "state_")) and c not in ("state_abb", "state_fips")]
state_minimum_wage[num] = state_minimum_wage[num].astype(float).round(4)

# One row per rate change --------------------------------------------------------
change_names = {
    "State": "state",
    "State Abbreviation": "state_abb",
    "State FIPS Code": "state_fips",
    "mw": "minimum_wage",
    "mw_healthinsurance": "minimum_wage_health_insurance",
    "mw_smallbusiness": "minimum_wage_small_business",
    "mw_youth": "minimum_wage_youth",
    "source_notes": "source_notes",
}


def change_dates(df):
    return pd.to_datetime(
        dict(year=df["year"], month=df["month"], day=df["day"])
    ).dt.date


up_c = up_changes.rename(columns=change_names)
up_c["date"] = change_dates(up_changes)
up_c["source"] = up_changes["source"]
up_c["data_source"] = "Vaghul and Zipperer (2016)"
up_c["rate_status"] = pd.NA
up_c["source_url"] = pd.NA
# Keep upstream changes up to 2022-12-31, where its data end: its rows dated
# 2023 or later were scheduled rates in 2022 and are replaced by the sourced
# extension rows. Rows with source "CURRENT" dated 2022-12-31 only mark the
# rate still in force on the last day of the upstream data, not a change.
up_c = up_c[
    (pd.to_datetime(up_c["date"]) < "2023-01-01") & (up_c["source"] != "CURRENT")
]

ext_c = ext_changes.rename(columns=change_names)
ext_c["date"] = change_dates(ext_changes)
ext_c["source"] = ext_changes["Source Agency"]
ext_c["source_url"] = ext_changes["Source URL"]
ext_c["rate_status"] = ext_changes["Rate Status"]
ext_c["data_source"] = "Hiring Cost Atlas extension"

cols_c = [
    "date",
    "state",
    "state_abb",
    "state_fips",
    "minimum_wage",
    "minimum_wage_health_insurance",
    "minimum_wage_small_business",
    "minimum_wage_youth",
    "data_source",
    "rate_status",
    "source",
    "source_url",
    "source_notes",
]
minimum_wage_changes = (
    pd.concat([up_c[cols_c], ext_c[cols_c]], ignore_index=True)
    .sort_values(["state", "date"])
    .reset_index(drop=True)
)
minimum_wage_changes["state_fips"] = minimum_wage_changes["state_fips"].astype(int)
for c in ["source", "source_notes"]:
    minimum_wage_changes[c] = (
        minimum_wage_changes[c].astype("string").str.replace(r"\s+", " ", regex=True).str.strip()
    )

# Saved in the same layout as readr::write_csv() (what ttsave() writes): UTF-8,
# "\n" line endings, missing values as NA.
if __name__ == "__main__":
    for name, df in {
        "state_minimum_wage": state_minimum_wage,
        "minimum_wage_changes": minimum_wage_changes,
    }.items():
        df.to_csv(f"{name}.csv", index=False, na_rep="NA", lineterminator="\n")
