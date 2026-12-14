# Weekly Wikipedia pageviews of esoteric and control topics, 2016-2026.
# Source: "Esoteric Topics on Wikipedia: Daily Pageviews 2016-2026 (v2)",
# https://github.com/Rosmaryn-Dev/wikipedia-esoteric-pageviews (CC BY 4.0),
# itself built from the Wikimedia Pageviews API (CC0) by its collecte.py script.
# The daily file (959,389 rows) is too large for TidyTuesday, so views are
# summed by ISO week (Monday start). Weeks with fewer than seven days of data
# (the first week of a series, and the incomplete last week) are dropped.

library(dplyr)
library(lubridate)

base_url <- "https://raw.githubusercontent.com/Rosmaryn-Dev/wikipedia-esoteric-pageviews/main/"

daily <- readr::read_csv(
  paste0(base_url, "daily.csv.gz"),
  col_types = "Dcccccdddd"
)

esoteric_pageviews <- daily |>
  mutate(week = floor_date(date, unit = "week", week_start = 1)) |>
  group_by(week, wikidata, topic, group, lang, article) |>
  summarise(
    n_days = n(),
    across(c(desktop, mobile_app, mobile_web, total), sum),
    .groups = "drop"
  ) |>
  filter(n_days == 7) |>
  select(-n_days) |>
  mutate(across(c(desktop, mobile_app, mobile_web, total), as.integer)) |>
  arrange(group, topic, lang, week)

articles <- readr::read_csv(
  paste0(base_url, "series.csv"),
  col_types = "cccccDDdd"
) |>
  select(wikidata, topic, group, lang, article, article_created) |>
  left_join(
    esoteric_pageviews |>
      group_by(wikidata, lang) |>
      summarise(
        first_week = min(week),
        n_weeks = n(),
        total_views = sum(as.numeric(total)),
        .groups = "drop"
      ),
    by = c("wikidata", "lang")
  ) |>
  arrange(group, topic, lang)
