# Minimal R quickstart for Chief Index Open CEO Panel
bench = read.csv("data/chiefindex_annual_turnover_benchmarks.csv", stringsAsFactors = FALSE)
recent = bench[bench$year >= 2016, ]
print(recent[, c("year", "total_sec_ceo_exits", "active_public_issuer_exits", "median_exit_tenure_years")], row.names = FALSE)
