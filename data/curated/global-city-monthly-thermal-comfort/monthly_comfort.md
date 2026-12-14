|variable|class|description|
|:---|:---|:---|
|city_id|integer|Study identifier for the urban area. Use this to distinguish places with the same name.|
|city|character|Urban area name as published in the study.|
|country_or_area|character|Country or area used to group the urban area in the study.|
|province|character|Province or equivalent for mainland Chinese areas. Blank elsewhere.|
|calendar_month|integer|Local calendar month, from 1 (January) to 12 (December). Each value pools that month across 2006–2025.|
|rank|integer|Global position among 689 areas for this month, by descending unrounded comfort score. Ties share the best tied position.|
|comfort_score|double|Monthly score from 0 to 100. Subtract cold_loss and heat_loss from 100 and apply a floor of zero.|
|cold_loss|double|Score points lost to cold in this month. Depends on how long and how far UTCI falls below 9 °C.|
|heat_loss|double|Score points lost to heat in this month. Depends on how long and how far UTCI rises above 26 °C.|
|neutral_fraction|double|Fraction of valid, population-weighted hours with UTCI from 9 to 26 °C inclusive. Multiply by 100 for percent.|
|cold_fraction|double|Fraction of valid, population-weighted hours with UTCI below 9 °C.|
|heat_fraction|double|Fraction of valid, population-weighted hours with UTCI above 26 °C.|
|valid_hours|double|Population-weighted hours with valid UTCI from 07:00 up to 22:00 local time, summed across all occurrences of this month.|
|coverage|double|Valid hours divided by all target hours in the monthly analysis window, expressed as a fraction from 0 to 1.|
