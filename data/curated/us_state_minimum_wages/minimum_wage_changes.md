|variable                     |class     |description                                                                                                                             |
|:----------------------------|:---------|:---------------------------------------------------------------------------------------------------------------------------------------|
|date                         |Date      |Date the state rate took (or takes) effect.                                                                                             |
|state                        |character |State name, or District of Columbia.                                                                                                    |
|state_abb                    |character |Two-letter postal abbreviation.                                                                                                         |
|state_fips                   |integer   |State FIPS code.                                                                                                                        |
|minimum_wage                 |double    |General state minimum wage from that date, in dollars per hour (the state rate itself, before comparing it with the federal minimum).  |
|minimum_wage_health_insurance|double    |Rate for employers that offer qualifying health insurance, where the state sets one (upstream rows only; empty in the extension).      |
|minimum_wage_small_business  |double    |Rate for small employers, where the state sets one (upstream rows only; empty in the extension).                                       |
|minimum_wage_youth           |double    |Youth rate, where the state sets one (upstream rows only; empty in the extension).                                                     |
|data_source                  |character |"Vaghul and Zipperer (2016)" for changes up to 2022 or "Hiring Cost Atlas extension" for changes from 2023.                             |
|rate_status                  |character |For extension rows: "in force" or "scheduled" (set in law or announced, not yet in effect). NA for upstream rows.                      |
|source                       |character |Upstream rows: the source document cited by Vaghul and Zipperer. Extension rows: the agency that publishes the rate.                    |
|source_url                   |character |Official page the rate was read from (extension rows only).                                                                             |
|source_notes                 |character |Upstream rows: the authors' notes on the source. Extension rows: the agency's own words giving the rate and date.                       |
