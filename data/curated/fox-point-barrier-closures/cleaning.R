# Clean data provided by Liam Freaney (Providence, on the record), who
# transcribed it from the U.S. Army Corps of Engineers' Fox Point Hurricane
# Barrier operation summaries, released under the Freedom of Information Act in
# October 2026. Archived at https://doi.org/10.5281/zenodo.25019316 (CC BY 4.0).
# No cleaning was necessary.
barrier_operations <- readr::read_csv(
  "https://raw.githubusercontent.com/lfreaney/fox-point-barrier/main/fox-point-closures-2010-2025.csv"
)
