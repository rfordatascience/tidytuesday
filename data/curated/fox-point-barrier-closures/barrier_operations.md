|variable          |class     |description                           |
|:-----------------|:---------|:-------------------------------------|
|year |double |Calendar year of the operation. |
|sheet_year |double |Year of the Corps' annual sheet the row is printed on. |
|row_no |double |Operation number as printed on the sheet; missing where the sheet leaves rows unnumbered. |
|type |character |Operation type, the Corps' code: FC flood control, W WaterFire (an arts event on the river), T test, FC/W a flood-control closure combined with a WaterFire event. |
|date |date |Date of the closure. |
|closed |time |Local time the gates were closed. |
|opened |time |Local time the gates were opened. |
|hours_closed |double |Hours from closing to opening, allowing for closures past midnight. |
|pumps_run |character |Numbers (1 to 5) of the pumps marked as run, separated by spaces. |
|n_pumps |double |Number of pumps run. |
|pump_times |character |Start and stop times for each pump, where the sheet prints them. |
|peak_outside_mllw |double |Peak water level outside the barrier (Narragansett Bay side), in feet above mean lower low water, as printed. |
|peak_inside_mllw |double |Peak water level inside the barrier (Providence River side), in feet above mean lower low water, as printed. |
|baro_inhg |double |Barometric pressure in inches of mercury, where printed. |
|river_flow_cfs |double |River flow in cubic feet per second, where printed. |
|remarks |character |The Corps' remark, as printed. |
|flag |character |How an unclear row was read during transcription (for example, an operation type inferred from a sheet with no type column). |
