|variable                         |class     |description                           |
|:--------------------------------|:---------|:-------------------------------------|
|make                             |character |Make, e.g. `Vauxhall`. |
|model                            |character |Model, with the DVSA's spellings tidied into one name per model, e.g. `Corsa`. |
|kind                             |character |`area` (one of the MOT's areas, such as `Brakes` or `Tyres`) or `reason` (one of the ten DVSA reasons for rejection the model fails on most). |
|name                             |character |The area, or the fail reason in plain English, e.g. `Tyre tread below 1.6mm`. |
|dvsa_reason_code                 |double    |The DVSA's reason-for-rejection code. Reasons only. |
|dvsa_wording                     |character |The DVSA's own wording for the reason. Reasons only. |
|rate_pct                         |double    |Share of the model's MOT tests (2022 to 2024, every age) that failed on this area or reason, in per cent. A test can fail on several items, so a model's rates add up to more than its fail rate. |
|national_rate_pct                |double    |The same share across all vehicles. Reasons only, and only where the reason is among the national top reasons. |
|times_national                   |double    |`rate_pct` divided by `national_rate_pct`. Reasons only. |
|area_vs_same_age_and_mileage_pct |double    |Areas only: the model's fails in that area against all vehicles of the same age and 20,000-mile band, in per cent. Negative is better than average. |
|model_mot_tests                  |double    |The model's MOT tests, 2022 to 2024. |
