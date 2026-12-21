# Saudi Arabia AI Statistics 2026
#
# The tidy tables are produced by cleaning.py in this folder, which
# documents the full provenance from the published dataset
# (SaudiWe 2026, DOI 10.5281/zenodo.25190857; data portal:
# https://saudiwe.com/en/data/). Values are transcribed from official
# Saudi sources without imputation; every row keeps its primary source
# and source URL.
#
# Run this script from this folder after running cleaning.py to
# regenerate the CSVs and data dictionaries in the standard
# TidyTuesday format.

# Load packages -----------------------------------------------------------

library(readr)
library(tidytuesdayR)

# Load the cleaned tables -------------------------------------------------

saudi_ai_indicators <- read_csv("saudi_ai_indicators.csv")
saudi_ai_events <- read_csv("saudi_ai_events.csv")

# Save datasets -----------------------------------------------------------

tt_save_dataset(saudi_ai_indicators, saudi_ai_events)
