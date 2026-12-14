# Time magazine Person of the Year

This week we are exploring all the people that have been named Person of the Year by Time Magazine. The dataset comes from the Wikipedia page "https://en.wikipedia.org/wiki/Time_Person_of_the_Year"

> This dataset contains all the people that have been named Person of the Year by Time magazine since it started in 1927. The Person of the Year features a person, group, idea, or object that "for better or for worse ... has done the most to influence the events of the year.".

**Reference**
Time Person of the Year. (2026, December 10). In Wikipedia. https://en.wikipedia.org/wiki/Time_Person_of_the_Year

**Questions**
- How many women have been named Person of the Year (POTY) by Time magazine compared to men? 
- What kinds of roles have POTY had throughout the decades? For example, look at key words like "President", "Athlete", "CEO", etc. and see if there are patterns throughout the years. 
- How many were under 30 when named POTY?

Thank you to [Gabriela Palomo-Munoz](https://github.com/GabsPalomo) for curating this week's dataset.

## The Data

```r
# Using R
# Option 1: tidytuesdayR R package 
## install.packages("tidytuesdayR")

tuesdata <- tidytuesdayR::tt_load('2026-12-15')
## OR
tuesdata <- tidytuesdayR::tt_load(2026, week = 50)

clean_table <- tuesdata$clean_table

# Option 2: Read directly from GitHub

clean_table <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-15/clean_table.csv')
```

```python
# Using Python
# Option 1: pydytuesday python library
## pip install pydytuesday

import pydytuesday

# Download files from the week, which you can then read in locally
pydytuesday.get_date('2026-12-15')

# Option 2: Read directly from GitHub and assign to an object

clean_table = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-15/clean_table.csv')
```

```julia
# Using Julia
# Option 1: TidierTuesday.jl library
## Pkg.add(url="https://github.com/TidierOrg/TidierTuesday.jl")

using TidierTuesday

# Download datasets for the week, and load them as a NamedTuple of DataFrames
data = tt_load("2026-12-15")

# Option 2: Read directly from GitHub and assign to an object with TidierFiles

clean_table = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-15/clean_table.csv")

# Option 3: Read directly from Github and assign without Tidier dependencies
clean_table = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-15/clean_table.csv", DataFrame)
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

### `clean_table.csv`

|variable    |class     |description                           |
|:-----------|:---------|:-------------------------------------|
|year        |double    |Year the person won Person of the Year by Time magazine. |
|name        |character |Full name of the Person of the Year. |
|times_named |double    |Number of times that person has been named Person of the Year by Time magazine. |
|gender      |character |Man, Woman, or Group, idea or object. |
|lifetime    |character |Year of birth and death of the person; if they are still alive then it will only show the birth year. |
|notes       |character |Description of why they were named Person of the Year. |
|runners-up  |character |Other people considered that year to be Person of the Year. |

## Cleaning Script

```r
# Clean data provided by Wikipedia.
library(httr2)
library(rvest)
library(dplyr)
library(stringr)
library(readr)

url <- "https://en.wikipedia.org/wiki/Time_Person_of_the_Year"

# 1) Download data directly 
page <- httr2::request(url) |>
  httr2::req_user_agent("R scraper for personal data analysis") |>
  # sends response 
  httr2::req_perform() |>
  httr2::resp_body_html()

# 2) Find table with data, keep the one with "Year" and "Choice" columns
tables <- page |> 
  # finds html elements 
  rvest::html_elements("table.wikitable") |>
  # returns tables in list
  rvest::html_table()

# Apply function to all tables to merge them
is_main <- vapply(tables, function(t) {
  nm <- names(t)
  any(str_detect(nm, "^Year")) && any(str_detect(nm, "^Choice"))
}, logical(1))

if (!any(is_main)) stop("Couldn't find the selections table. Wikipedia may have changed the layout.")
raw <- tables[[which(is_main)[1]]] |>
  # guard against blank column names
  tibble::as_tibble(.name_repair = "unique")         

# 3) Clean dataset a bit 
# Function to remove footnotes from cells 
remove_footnotes <- function(x) str_squish(str_remove_all(x, "\\[[^\\]]*\\]"))

# Clean the database
clean_table <- raw |>
  # remove column image because it's empty
  select(-any_of("Image")) |>                      
  mutate(across(everything(), as.character),
         across(everything(), remove_footnotes)) |>
  # change --N/a to NA
  mutate(Lifetime = if_else(str_detect(Lifetime, 
                                       regex("n/a", 
                                             ignore_case = TRUE)),
                            NA_character_, 
                            Lifetime)) |>
  rename(year = matches("^Year"), name = matches("^Choice")) |> 
  mutate(year = parse_number(year)) |>
  filter(!is.na(year), name != "") |>
  distinct() |> 
  # Repeat honorees carry a number in parentheses, "Franklin D. Roosevelt (3)"
  # Move number to its own column (first-time honorees get 1) and drop it
  # from the name
  mutate(
    times_named = parse_number(str_extract(name, "\\((\\d+)[^)]*\\)\\s*$")),
    times_named = coalesce(times_named, 1),
    name      = str_squish(str_remove(name, "\\s*\\(\\d+[^)]*\\)\\s*$"))
  ) |>
  relocate(times_named, .after = name)

# Column names to lower case 
names(clean_table) <- str_to_lower(str_replace_all(names(clean_table), "\\W+", "_"))

# 4) Add a gender column 
# Wikipedia does not have a gender column but because there are only 8 women 
# named POTY then we can just add those manually
group_pattern <- regex("^(the |you$|american women|u\\.s\\.|ebola)", 
                       ignore_case = TRUE)

women <- c("Wallis Simpson", 
           "Soong Mei-ling", 
           "Elizabeth II", 
           "Corazon Aquino",
           "Angela Merkel", 
           "Greta Thunberg", 
           "Kamala Harris", 
           "Taylor Swift")

clean_table <- clean_table |>
  mutate(gender = case_when(
    str_detect(name, group_pattern) ~ "Group, idea or object",
    str_detect(name, regex(paste(women, collapse = "|"), 
                             ignore_case = TRUE)) ~ "Woman",
    TRUE ~ "Man"
  )) |>
  relocate(gender, .after = times_named)

# Check: every woman in the list should show up here (8 rows). If one is
# missing, Wikipedia spells her name differently; fix it in `women` above.
print(clean_table |> filter(gender == "Woman") |> select(year, name))
# how many times each gender (group, man, woman) appears 
print(count(clean_table, gender))

## End

```
