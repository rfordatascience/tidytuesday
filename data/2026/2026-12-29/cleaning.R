# Clean data provided by Butler, L.-A., Matthias, L., Simard, M.-A., Mongeon, P., & Haustein, S. (2023). The Oligopoly's Shift to Open Access. How the Big Five Academic Publishers Profit from Article Processing Charges. Quantitative Science Studies (2023) 4 (4): 778–799. https://doi.org/10.1162/qss_a_00272
# No cleaning was necessary.

library(readr)

apc <- readr::read_csv("https://zenodo.org/records/7086420/files/APCs.csv?download=1")

countries <- readr::read_csv("https://zenodo.org/records/7086420/files/countries.csv?download=1")

oecd <- readr::read_csv("https://zenodo.org/records/7086420/files/oecd.csv?download=1")

