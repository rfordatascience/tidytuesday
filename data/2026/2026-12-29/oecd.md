|variable         |class     |description |
|:----------------|:---------|:-----------|
|sourceid-year-oa |character |Unique identifier for each journal-year-OA status combination. |
|source_id        |double    |Internal journal identifier. |
|parent_publisher |character |Publishing company that publishes the journal. Imprints and subsidiary publishers were assigned to parent oligopoly publisher Elsevier, Sage, Springer-Nature, Taylor & Francis or Wiley. |
|pub_year         |double    |Publication year. |
|oa_status        |character |Publisher OA status (gold or hybrid OA) according to Unpaywall April 2022 dataset. |
|oecd_major       |character |Major discipline for journal-level classification based on the OECD Fields of Science and Technology (FOS) Classification in the Frascati Manual. |
|n_dois           |double    |Number of fractionalized publications per country, journal, year and OA status. Publications were fractionalized according to co-authors. For example, if a paper was published by one author from Canada and one author from Germany, 0.5 publications were assigned to each country. |
|apc_lower        |character |Lower estimate of APC for this journal and year. |
|apc_total        |double    |Total fractionalized amount of lower estimate of APCs per country, journal, year and OA status. |

