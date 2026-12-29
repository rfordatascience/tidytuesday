"""Build the monthly TidyTuesday table from the v1.4.7 release."""

from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

import pandas as pd


SOURCE = (
    "https://raw.githubusercontent.com/lisiqi1983/global-city-thermal-comfort/"
    "facf9da26c301fd75c12b72604f084c857ecb274/data/calendar_rankings.csv"
)

with urlopen(SOURCE, timeout=60) as response:
    rankings = pd.read_csv(BytesIO(response.read()))

# Keep the original units and column names. Group each city's twelve months
# together so its seasonal cycle can also be read straight from the CSV.
columns = [
    "city_id", "city", "country_or_area", "province", "calendar_month",
    "rank", "comfort_score", "cold_loss", "heat_loss", "neutral_fraction",
    "cold_fraction", "heat_fraction", "valid_hours", "coverage",
]
monthly_comfort = rankings[columns].sort_values(["city_id", "calendar_month"])
monthly_comfort.to_csv(Path(__file__).with_name("monthly_comfort.csv"), index=False)
