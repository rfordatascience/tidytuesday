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

