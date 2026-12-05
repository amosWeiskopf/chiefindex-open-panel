"""Minimal example loading the Chief Index open CEO panel."""
import csv
import statistics
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def main():
    bench_path = DATA_DIR / "chiefindex_annual_turnover_benchmarks.csv"
    with bench_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print("Annual CEO turnover summary (2016 to 2026 YTD):")
    print(f"{'Year':>6}  {'Total SEC Exits':>15}  {'Active Public':>13}  {'Median Tenure (y)':>17}")
    for r in rows:
        if int(r["year"]) >= 2016:
            print(
                f"{r['year']:>6}  {r['total_sec_ceo_exits']:>15}  "
                f"{r['active_public_issuer_exits']:>13}  {r['median_exit_tenure_years']:>17}"
            )

    sample_path = DATA_DIR / "sample_ceo_tenures_500.csv"
    with sample_path.open(newline="", encoding="utf-8") as f:
        tenures = [float(r["tenure_years"]) for r in csv.DictReader(f) if r["tenure_years"] and float(r["tenure_years"]) > 0]
    print(f"\nSample top-500 median tenure: {statistics.median(tenures):.2f} years (n={len(tenures)})")


if __name__ == "__main__":
    main()
