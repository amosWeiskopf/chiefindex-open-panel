-- Quickstart SQL for DuckDB against the Chief Index open panel CSVs.
-- After extracting chiefindex-open-panel-v2026.4.tar.gz, point to the full CSV.

SELECT
  sector,
  COUNT(*) AS sitting_ceos,
  ROUND(MEDIAN(tenure_years), 2) AS median_tenure_years
FROM read_csv_auto('data/sample_ceo_tenures_500.csv')
WHERE is_current = true AND tenure_years > 0
GROUP BY sector
ORDER BY sitting_ceos DESC;
