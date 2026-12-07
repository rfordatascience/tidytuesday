from pathlib import Path

import pandas as pd

# Best Friends Animal Society state rankings, compiled by Moe Kahok / Wagopedia.
source = (
    "https://raw.githubusercontent.com/wagopedia/open-datasets/"
    "ed2e72a1b4098a5d2fbcd68d79555546cc22e6e8/"
    "shelter-lifesaving-by-state/shelter-lifesaving-by-state-2025.csv"
)
shelter_lifesaving = pd.read_csv(source, na_values=["Not published"]).rename(columns={
    "Rank (closest to no-kill first)": "rank",
    "State": "state",
    "Gap Value Used for Ranking": "gap",
    "Gap Is an Upper Bound (<50 published as <50)": "gap_is_upper_bound",
    "Share of U.S. Gap (%)": "share_of_us_gap_pct",
    "No-Kill Statewide in 2025": "no_kill_statewide",
    "Save Rate 2025 (only where Best Friends published it)": "save_rate",
    "Save Rate Source": "save_rate_source",
}).drop(columns="Additional Pets to Save to Reach No-Kill (dogs + cats)")

for column in ["no_kill_statewide", "gap_is_upper_bound"]:
    shelter_lifesaving[column] = shelter_lifesaving[column].map({"yes": True, "no": False})

# Retain qualifiers such as "<0.1" and "Just over 80%" as published.
shelter_lifesaving.to_csv(Path(__file__).with_name("shelter_lifesaving.csv"), index=False)

