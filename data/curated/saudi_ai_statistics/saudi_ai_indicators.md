|variable |class |description |
|:--------|:-----|:-----------|
|indicator |character |Machine-readable indicator identifier (snake_case) |
|indicator_label |character |Human-readable indicator name as published in the source dataset |
|category |character |Indicator group: business_registrations, establishment_adoption, government, public_awareness, talent, training |
|year |integer |Reference year of the observation |
|value |double |Observed value (see unit); counts are whole numbers, percentages are on a 0-100 scale |
|unit |character |Unit of value: count, percent, or percent_per_year |
|change_note |character |Change or qualifier as published by the source (e.g. '+31% YoY', '1.2M+ by July 2026'); empty when the source gives none |
|source |character |Primary source of the figure (e.g. GASTAT, SDAIA State of AI study, Saudi Ministry of Commerce via SPA) |
|source_url |character |URL of the primary source document or release |
|as_of |character |Reference period as published (year, year-month, or year-quarter) |
