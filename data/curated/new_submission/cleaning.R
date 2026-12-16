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
