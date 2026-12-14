|variable       |class     |description                                                                                                                                         |
|:--------------|:---------|:---------------------------------------------------------------------------------------------------------------------------------------------------|
|year           |integer   |Calendar year.                                                                                                                                      |
|state          |character |State name, or District of Columbia.                                                                                                                |
|state_abb      |character |Two-letter postal abbreviation.                                                                                                                     |
|state_fips     |integer   |State FIPS code.                                                                                                                                    |
|federal_minimum|double    |Lowest federal minimum wage in force on any day of the year, in dollars per hour.                                                                   |
|federal_average|double    |Federal minimum wage averaged over the days of the year, in dollars per hour.                                                                       |
|federal_maximum|double    |Highest federal minimum wage in force on any day of the year, in dollars per hour.                                                                  |
|state_minimum  |double    |Lowest applicable minimum wage in the state on any day of the year (the higher of the state and federal rates), in dollars per hour.               |
|state_average  |double    |Applicable minimum wage in the state (the higher of the state and federal rates) averaged over the days of the year, in dollars per hour.          |
|state_maximum  |double    |Highest applicable minimum wage in the state on any day of the year (the higher of the state and federal rates), in dollars per hour.              |
|data_source    |character |"Vaghul and Zipperer (2016)" for 1974-2022 or "Hiring Cost Atlas extension" for 2023-2027.                                                          |
|rate_status    |character |For 2023-2027 rows: "in force" (rates already in effect when read) or "scheduled" (set in law or announced by the agency, not yet in effect). NA for upstream rows.|
|source_agency  |character |Agency whose page gives the rate (2023-2027 rows only).                                                                                             |
|source_url     |character |Official page the rate was read from (2023-2027 rows only).                                                                                         |
