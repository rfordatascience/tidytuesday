# Reported Treasure Finds

This week we're exploring reported treasure finds in England, Wales, and Northern Ireland!

> A treasure find is when a single or group of items is discovered which contains at least one item that may meet the legal definition of treasure in place at the time of the find.

* Which areas contain the most treasure?
* Did Covid-19 lockdowns have an impact on the amount of treasure found?
* Which areas are increasing in finds and which are decreasing?

Thank you to [Nicola Rennie](https://github.com/nrennie) for curating this week's dataset.

## The Data

```r
# Using R
# Option 1: tidytuesdayR R package 
## install.packages("tidytuesdayR")

tuesdata <- tidytuesdayR::tt_load('2026-12-22')
## OR
tuesdata <- tidytuesdayR::tt_load(2026, week = 51)

treasure <- tuesdata$treasure

# Option 2: Read directly from GitHub

treasure <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-22/treasure.csv')
```

```python
# Using Python
# Option 1: pydytuesday python library
## pip install pydytuesday

import pydytuesday

# Download files from the week, which you can then read in locally
pydytuesday.get_date('2026-12-22')

# Option 2: Read directly from GitHub and assign to an object

treasure = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-22/treasure.csv')
```

```julia
# Using Julia
# Option 1: TidierTuesday.jl library
## Pkg.add(url="https://github.com/TidierOrg/TidierTuesday.jl")

using TidierTuesday

# Download datasets for the week, and load them as a NamedTuple of DataFrames
data = tt_load("2026-12-22")

# Option 2: Read directly from GitHub and assign to an object with TidierFiles

treasure = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-22/treasure.csv")

# Option 3: Read directly from Github and assign without Tidier dependencies
treasure = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-22/treasure.csv", DataFrame)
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

### `treasure.csv`

|variable |class     |description                           |
|:--------|:---------|:-------------------------------------|
|Area     |character |Name of the area where the treasure was found. Areas pre-2008 may not be directly comparable with 2012 to 2025 due to boundary changes. |
|Country  |character |Name of the country where the treasure was found. |
|Year     |double    |Year the treasure was found. Data for 2009, 2010, 2011 are unavailable. Data for 2025 is provisional. |
|n        |double    |Number of treasure finds. |

## Cleaning Script

```r
library(readODS)
library(readxl)
library(tidyverse)

download.file(
  "https://assets.publishing.service.gov.uk/media/6b1935bc984d0a9fa8f8b23e/Reported_Treasure_Finds_2024_and_2025_Data_Tables.ods",
  "treasure/raw_data/treasure2025.ods",
  mode = "wb"
)
download.file(
  "https://assets.publishing.service.gov.uk/media/5a749e83ed915d0e8bf19c66/Summary_of_all_treasure_cases_1997_2008_by_geographic_area__2_.xls",
  "treasure/raw_data/treasure2008.xls",
  mode = "wb"
)

# Newer data --------------------------------------------------------------

data2025_eng <- read_ods("treasure/raw_data/treasure2025.ods", sheet = "Table_1b", skip = 6)
data2025_w <- read_ods("treasure/raw_data/treasure2025.ods", sheet = "Table_1c", skip = 6)
data2025_ni <- read_ods("treasure/raw_data/treasure2025.ods", sheet = "Table_1d", skip = 6)

clean2025_eng <- data2025_eng |>
  rename(
    `2025` = `2025 (prov.)`,
    Area = County
  ) |>
  mutate(Country = "England", .after = 1) |>
  mutate(across(`2012`:`2025`, as.numeric))

clean2025_w <- data2025_w |>
  rename(
    `2025` = `2025 (prov.)`,
    Area = County
  ) |>
  mutate(Country = "Wales", .after = 1) |>
  mutate(across(`2012`:`2025`, as.numeric))

clean2025_ni <- data2025_ni |>
  rename(
    `2025` = `2025 (prov.)`,
    Area = County
  ) |>
  mutate(Country = "Northern Ireland", .after = 1) |>
  mutate(across(`2012`:`2025`, as.numeric))

clean2025 <- bind_rows(clean2025_eng, clean2025_w, clean2025_ni) |>
  mutate(
    Area = str_remove_all(Area, "\\s*(\\([^)]*\\)|\\[[^]]*\\])")
  )

# Historic data -----------------------------------------------------------

data2008 <- read_xls("treasure/raw_data/treasure2008.xls", col_names = FALSE)
new_names <- data2008 |>
  slice_head(n = 4) |>
  fill(everything(), .direction = "updown") |>
  distinct()

clean2008 <- read_xls("treasure/raw_data/treasure2008.xls", skip = 3)
colnames(clean2008) <- new_names

historic_data <- clean2008 |>
  select(1:`2008`) |>
  select(-starts_with("1997")) |>
  rename(Area = `Summary of all treasure cases, 1997- 2008, by geographic area`) |>
  mutate(
    Country = if_else(
      Area %in% c("England", "Wales", "Northern Ireland"), Area, NA
    ), .after = 1
  ) |>
  fill(Country, .direction = "up") |>
  filter_out(Area %in% c("England", "Wales", "Northern Ireland")) |>
  filter_out(is.na(Area)) |>
  filter_out(is.na(Country)) |>
  mutate(across(`1998`:`2008`, ~ replace_na(.x, 0))) |>
  mutate(
    Area = if_else(
      str_starts(Area, "County"), str_remove(Area, "County "), Area
    )
  ) |>
  mutate(Area = case_when(
    Area == "Isle of` Wight" ~ "Isle of Wight",
    TRUE ~ Area
  ))

# Combine data ------------------------------------------------------------

# Data for 2025 are provisional
# Data for 2009, 2010, 2011 are unavailable
# Areas pre-2008 may not be directly comparable with 2012 - 2025 due to boundary changes

treasure <- historic_data |>
  full_join(clean2025,
            by = c("Area", "Country")
  ) |>
  mutate(across(`1998`:`2025`, ~ replace_na(.x, 0))) |>
  pivot_longer(
    -c(Area, Country),
    names_to = "Year", values_to = "n"
  ) |>
  mutate(Year = as.numeric(Year)) |>
  arrange(Country, Area, Year)

```
