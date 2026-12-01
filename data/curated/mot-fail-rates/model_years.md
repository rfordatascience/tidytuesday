|variable                    |class     |description                           |
|:---------------------------|:---------|:-------------------------------------|
|make                        |character |Make, e.g. `Toyota`. |
|model                       |character |Model, with the DVSA's spellings tidied into one name per model, e.g. `Yaris`. |
|segment                     |character |Body type, e.g. `Small car`, `Executive car`, `Van`. |
|year_first_registered       |double    |Year the vehicles were first registered, e.g. `2015`. One row per model and year with 1,000 or more MOT tests. |
|mot_tests                   |double    |MOT tests on that model and year, 2022 to 2024, retests left out. |
|fail_rate_pct               |double    |Share of those tests that failed at the first attempt, in per cent. |
|vs_same_age_and_mileage_pct |double    |The fail rate against all vehicles of the same age (in whole years) and the same 20,000-mile band, in per cent. Each test is weighed against the national rate for its age and band, so a figure of `-20` means 20% fewer fails than an average vehicle of the same age and mileage would have had. |
|median_miles                |double    |Median odometer reading recorded at those tests, in miles. |
|typical_age_years           |double    |The age, in years, at which most of those tests were taken. |
