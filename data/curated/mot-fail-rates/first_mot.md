|variable                             |class     |description                           |
|:------------------------------------|:---------|:-------------------------------------|
|make                                 |character |Make, e.g. `Ford`. |
|model                                |character |Model, with the DVSA's spellings tidied into one name per model, e.g. `Fiesta`. |
|segment                              |character |Body type, e.g. `Small car`, `Family SUV`, `Van`. |
|first_mot_tests                      |double    |First MOTs counted for the model, 2022 to 2024: tests taken 3 to 4 years after first registration, retests left out. |
|first_mot_fail_rate_pct              |double    |Share of those first MOTs that failed at the first attempt, in per cent. A car that passed after a repair during the test counts as a fail. |
|times_national_rate                  |double    |`first_mot_fail_rate_pct` divided by the national first MOT fail rate (12.3%). |
|median_miles_at_first_mot            |double    |Median odometer reading recorded at the first MOT, in miles. |
|all_ages_fail_rate_pct               |double    |The model's first-time fail rate across MOTs at every age, 2022 to 2024, in per cent. |
|all_ages_vs_same_age_and_mileage_pct |double    |That all-ages rate against vehicles of the same age and 20,000-mile band, in per cent. Negative is better than average, e.g. `-20` means 20% fewer fails than expected. |
|ranked                               |logical   |`TRUE` when the model is a car with 1,000 or more first MOTs and typical mileage. Vans, pickups, taxis, campervans and models whose median mileage at age three is over 60,000 read `FALSE`. |
