|variable        |class     |description                           |
|:---------------|:---------|:-------------------------------------|
|wikidata        |character |Wikidata item of the topic, the same in every language. |
|topic           |character |English Wikipedia title of the topic. |
|group           |character |Either "esoteric" or "control". |
|lang            |character |Wikipedia language edition: de, en, es, fr, it or pt. |
|article         |character |Title of the article in that language edition, as of December 2026. |
|article_created |date      |Date of the first revision of the article, from the MediaWiki API. |
|first_week      |date      |First complete week of the article in esoteric_pageviews. |
|n_weeks         |integer   |Number of weeks of the article in esoteric_pageviews. |
|total_views     |double    |Total views of the article over all its weeks in esoteric_pageviews. |
