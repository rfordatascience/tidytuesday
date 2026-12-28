# Open Access Article Processing Charges

This week we are exploring how much researchers pay to publish their work in open access journals. 
The data is available on [Zenodo](https://doi.org/10.5281/zenodo.7086420) and comes from 
a paper by [Butler and colleagues (2023)](https://direct.mit.edu/qss/article/4/4/778/118070/The-oligopoly-s-shift-to-open-access-How-the-big).  
This study estimated the article processing charges (APCs) collected by five big academic 
publishers: Elsevier, Sage, Springer Nature, Taylor & Francis and Wiley.

> Using publication data from WoS, OA status from Unpaywall, and annual APC prices from open data sets and historical fees retrieved via the Internet Archive Wayback Machine, 
we estimate that globally authors paid $1.06 billion in publication fees to these publishers from 2015–2018.

The dataset this week includes estimated APCs (in US dollars) for 6,252 journals from 2015 
until 2018, along with breakdowns by country and discipline.

- Which publishers make the most from APCs, and does it come from gold or hybrid journals?
- How have APCs changed over this period?
- Which disciplines pay the most to publish open access?

Thank you to [Jen Richmond](https://github.com/jenrichmond) for curating this week's dataset.

## The Data

```r
# Using R
# Option 1: tidytuesdayR R package 
## install.packages("tidytuesdayR")

tuesdata <- tidytuesdayR::tt_load('2026-12-29')
## OR
tuesdata <- tidytuesdayR::tt_load(2026, week = 52)

apc <- tuesdata$apc
countries <- tuesdata$countries
oecd <- tuesdata$oecd

# Option 2: Read directly from GitHub

apc <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/apc.csv')
countries <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/countries.csv')
oecd <- readr::read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/oecd.csv')
```

```python
# Using Python
# Option 1: pydytuesday python library
## pip install pydytuesday

import pydytuesday

# Download files from the week, which you can then read in locally
pydytuesday.get_date('2026-12-29')

# Option 2: Read directly from GitHub and assign to an object

apc = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/apc.csv')
countries = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/countries.csv')
oecd = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/oecd.csv')
```

```julia
# Using Julia
# Option 1: TidierTuesday.jl library
## Pkg.add(url="https://github.com/TidierOrg/TidierTuesday.jl")

using TidierTuesday

# Download datasets for the week, and load them as a NamedTuple of DataFrames
data = tt_load("2026-12-29")

# Option 2: Read directly from GitHub and assign to an object with TidierFiles

apc = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/apc.csv")
countries = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/countries.csv")
oecd = read_csv("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/oecd.csv")

# Option 3: Read directly from Github and assign without Tidier dependencies
apc = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/apc.csv", DataFrame)
countries = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/countries.csv", DataFrame)
oecd = CSV.read("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2026/2026-12-29/oecd.csv", DataFrame)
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

### `apc.csv`

|variable         |class     |description |
|:----------------|:---------|:-----------|
|sourceid-year-oa |character |Unique identifier for each journal-year-OA status combination. |
|source_id        |double    |Internal journal identifier. |
|source_title     |character |Journal name. |
|journal_name     |character |Journal name (alternative spelling). |
|issn_print       |character |Journal ISSN print version. |
|issn_e           |character |Journal ISSN electronic version. |
|parent_publisher |character |Publishing company that publishes the journal. Imprints and subsidiary publishers were assigned to parent oligopoly publisher Elsevier, Sage, Springer-Nature, Taylor & Francis or Wiley. |
|oa_status        |character |Publisher OA status (gold or hybrid OA) according to Unpaywall April 2022 dataset. |
|pub_year         |double    |Publication year. |
|n_doi            |double    |Number of publications with a DOI per journal, year and OA status. |
|apc_lower_total  |double    |Total amount of lower estimate of APCs per journal, year and OA status. |
|apc_ lower       |character |Lower estimate of APC for this journal and year. |
|apc_lower_source |character |Datasource for determining lower estimate of APC for this journal and year. |
|apc_upper_total  |double    |Total amount of upper estimate of APCs per journal, year and OA status. |
|apc_ upper       |character |Upper estimate of APC for this journal and year. |
|apc_upper_source |character |Datasource for determining upper estimate of APC for this journal and year. |
|notes            |character |Additional information about retrieving APC. |

### `countries.csv`

|variable         |class     |description |
|:----------------|:---------|:-----------|
|sourceid-year-oa |character |Unique identifier for each journal-year-OA status combination. |
|source_id        |double    |Internal journal identifier. |
|parent_publisher |character |Publishing company that publishes the journal. Imprints and subsidiary publishers were assigned to parent oligopoly publisher Elsevier, Sage, Springer-Nature, Taylor & Francis or Wiley. |
|pub_year         |double    |Publication year. |
|oa_status        |character |Publisher OA status (gold or hybrid OA) according to Unpaywall April 2022 dataset. |
|country          |character |Country extracted from addresses of author affiliations. |
|n_dois           |double    |Number of fractionalized publications per country, journal, year and OA status. Publications were fractionalized according to co-authors. For example, if a paper was published by one author from Canada and one author from Germany, 0.5 publications were assigned to each country. |
|apc_lower        |character |Lower estimate of APC for this journal and year. |
|apc_total        |character |Total fractionalized amount of lower estimate of APCs per country, journal, year and OA status. |

### `oecd.csv`

|variable         |class     |description |
|:----------------|:---------|:-----------|
|sourceid-year-oa |character |Unique identifier for each journal-year-OA status combination. |
|source_id        |double    |Internal journal identifier. |
|parent_publisher |character |Publishing company that publishes the journal. Imprints and subsidiary publishers were assigned to parent oligopoly publisher Elsevier, Sage, Springer-Nature, Taylor & Francis or Wiley. |
|pub_year         |double    |Publication year. |
|oa_status        |character |Publisher OA status (gold or hybrid OA) according to Unpaywall April 2022 dataset. |
|oecd_major       |character |Major discipline for journal-level classification based on the OECD Fields of Science and Technology (FOS) Classification in the Frascati Manual. |
|n_dois           |double    |Number of fractionalized publications per country, journal, year and OA status. Publications were fractionalized according to co-authors. For example, if a paper was published by one author from Canada and one author from Germany, 0.5 publications were assigned to each country. |
|apc_lower        |character |Lower estimate of APC for this journal and year. |
|apc_total        |double    |Total fractionalized amount of lower estimate of APCs per country, journal, year and OA status. |

## Cleaning Script

```r
# Clean data provided by Butler, L.-A., Matthias, L., Simard, M.-A., Mongeon, P., & Haustein, S. (2023). The Oligopoly's Shift to Open Access. How the Big Five Academic Publishers Profit from Article Processing Charges. Quantitative Science Studies (2023) 4 (4): 778–799. https://doi.org/10.1162/qss_a_00272
# No cleaning was necessary.

library(readr)

apc <- readr::read_csv("https://zenodo.org/records/7086420/files/APCs.csv?download=1")

countries <- readr::read_csv("https://zenodo.org/records/7086420/files/countries.csv?download=1")

oecd <- readr::read_csv("https://zenodo.org/records/7086420/files/oecd.csv?download=1")

```
