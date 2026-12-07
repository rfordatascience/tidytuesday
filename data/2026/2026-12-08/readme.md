# Shelter lifesaving by state in 2025

How many more dogs and cats would shelters in each state need to save for every shelter to reach a 90% save rate? Best Friends Animal Society calls this count the no-kill gap. Compare each state's share of the national gap, or explore how states with similar ranks can differ in the number of animals involved.

Moe Kahok (Wagopedia) compiled these 2025 state rankings from Best Friends Animal Society releases. The [source dataset](https://doi.org/10.5281/zenodo.24297214) is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This edition shortens column names and represents published bounds with explicit flags. Statewide save rates are available only for some states.

Thank you to [Moe Kahok (Wagopedia) and Saikushal185](https://github.com/Saikushal185) for curating this week's dataset.

## The Data

```r
# Using R
# Option 1: tidytuesdayR R package 
## install.packages("tidytuesdayR")

tuesdata <- tidytuesdayR::tt_load('2026-12-08')
## OR
tuesdata <- tidytuesdayR::tt_load(2026, week = 49)

shelter_lifesaving <- tuesdata$shelter_lifesaving

# Option 2: Read directly from GitHub

shelter_lifesaving <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-08/shelter_lifesaving.csv')
```

```python
# Using Python
# Option 1: pydytuesday python library
## pip install pydytuesday

import pydytuesday

# Download files from the week, which you can then read in locally
pydytuesday.get_date('2026-12-08')

# Option 2: Read directly from GitHub and assign to an object

shelter_lifesaving = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-08/shelter_lifesaving.csv')
```

```julia
# Using Julia
# Option 1: TidierTuesday.jl library
## Pkg.add(url="https://github.com/TidierOrg/TidierTuesday.jl")

using TidierTuesday

# Download datasets for the week, and load them as a NamedTuple of DataFrames
data = tt_load("2026-12-08")

# Option 2: Read directly from GitHub and assign to an object with TidierFiles

shelter_lifesaving = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-08/shelter_lifesaving.csv")

# Option 3: Read directly from Github and assign without Tidier dependencies
shelter_lifesaving = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-08/shelter_lifesaving.csv", DataFrame)
```

## How to Participate

- [Explore the data](https://r4ds.hadley.nz/), watching out for interesting relationships. We would like to emphasize that you should not draw conclusions about **causation** in the data. There are various moderating variables that affect all data, many of which might not have been captured in these datasets. As such, our suggestion is to use the data provided to practice your data tidying and plotting techniques, and to consider for yourself what nuances might underlie these relationships.
- Create a visualization, a model, a [Quarto](https://quarto.org/) report, a [shiny app](https://shiny.posit.co/), or some other piece of data-science-related output, using R, Python, or another programming language.
- [Share your output and the code used to generate it](../../../sharing.md) on social media with the #TidyTuesday hashtag.
- [Submit your own dataset!](../../../pr_instructions.md)

### PydyTuesday: A Posit collaboration with TidyTuesday

- Exploring the TidyTuesday data in Python? Posit has some extra resources for you! Have you tried making a [Quarto dashboard](https://quarto.org/docs/dashboards/)? Find videos and other resources in [Posit's PydyTuesday repo](https://github.com/posit-dev/python-tidytuesday-challenge).
- Share your work with the world using the hashtags #TidyTuesday and #PydyTuesday so that Posit has the chance to highlight your work, too!
- Deploy or share your work however you want! If you'd like a super easy way to publish your work, give [Connect Cloud](https://connect.posit.cloud/) a try.

## Data Dictionary

### `shelter_lifesaving.csv`

| variable | class | description |
|:---|:---|:---|
| rank | integer | Published rank from smallest to largest no-kill gap. |
| state | character | State name or District of Columbia. |
| gap | integer | Additional dogs and cats to save for every shelter to reach a 90% save rate. A value of 50 is an exclusive upper bound when flagged. |
| gap_is_upper_bound | logical | Whether the source reported the gap as fewer than 50 animals. |
| share_of_us_gap_pct | character | State share of the national gap in percent, including values reported as less than 0.1. |
| no_kill_statewide | logical | Whether every shelter in the state reached the 90% save-rate threshold. |
| save_rate | character | Statewide save rate as published, retaining qualifiers. Missing where unavailable. |
| save_rate_source | character | Source for the statewide save rate, when available. |

## Cleaning Script

```python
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

```
