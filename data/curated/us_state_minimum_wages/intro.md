This week we're exploring US state minimum wages from 1974 to 2027. The data
for 1974-2022 come from Kavya Vaghul and Ben Zipperer's
[historical minimum wage data](https://github.com/benzipperer/historicalminwage),
and the years 2023-2027 come from an
[extension built on the same rules](https://doi.org/10.5281/zenodo.24844325),
where every new row names the agency page the rate was read from.

> State minimum wages from 2023-01-01 in the column schema of Vaghul and
> Zipperer's state panels, so a study that uses their files can append these
> rows. Rates as of 2026-12-04: rows after that day are rates scheduled in law
> or announced by the agency on that day.

The annual table follows the upstream rule: a state's minimum wage on a day is
the higher of the state rate and the federal rate, and each year's minimum,
average and maximum are taken over its days. The federal minimum wage has been
$7.25 since July 24, 2009. Years with a day without a sourced rate are left
out: Michigan 2025, and District of Columbia and Oregon 2027, whose July 2027
rates are not published yet. The changes table has rows for 40
jurisdictions; the other 11 have no rate changes in the source files.

- How far apart are the highest state minimum wage and the federal floor, and
  when did the gap start to widen?
- Which states have never set a minimum wage above the federal one?
- How many states raise their minimum wage on January 1, and how many on other
  dates such as July 1?
- How do the state minimums compare once adjusted for inflation (for example
  with the CPI-U from the Bureau of Labor Statistics)?
