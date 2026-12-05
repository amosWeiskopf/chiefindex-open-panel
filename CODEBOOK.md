# Chief Index Open Public-Company CEO Tenure and Governance Panel (2003 to 2026)

Release version: `v2026.4` (snapshot date: `2026-12-05`)
Publisher: Chief Index (Tevelis Limited)
Canonical portal: https://chiefindex.com/research
Live open panel: https://chiefindex.com/data/open-academic-panel.csv
Methodology: https://chiefindex.com/methodology
License: Creative Commons Attribution 4.0 International (CC BY 4.0)

## Overview

This open dataset provides primary-filing-sourced CEO tenure spells, executive identifiers (`CIX`), SEC company crosswalks, and annual turnover benchmarks across US and international SEC-registered public issuers. Every tenure row carries a direct provenance URL to its source SEC EDGAR filing or official exchange disclosure.

### Coverage summary (`v2026.4`, as of 2026-12-05)

- **CEO tenure spells (`chiefindex_ceo_tenures_2003_2026.csv`)**: `37,784` deduplicated CEO, Co-CEO, and Interim CEO tenures (`100%` sourced with primary `provenance_url`).
- **Company crosswalk (`chiefindex_companies_crosswalk.csv`)**: `45,722` SEC-registered issuers (`9,079` active public issuers and `36,643` historical/delisted issuers) mapped across `sec_cik`, `lei`, `primary_ticker`, `sic_code`, and GICS `sector`.
- **Annual turnover benchmarks (`chiefindex_annual_turnover_benchmarks.csv`)**: Yearly counts of total SEC CEO exits, active public-issuer exits, interim exits, and median/mean departing tenures from `2006` through `2026` YTD (`2026-12-05`).
- **Scheduled upcoming handovers (`chiefindex_scheduled_2027_handovers.csv`)**: Confirmed upcoming CEO transitions already disclosed via SEC Form 8-K Item 5.02 with effective dates from `2026-12-31` onward.

### Relation to prior open CEO datasets

Gentry, Harrison, Quigley, and Boivie (2021, *Strategic Management Journal*, Zenodo DOI `10.5281/zenodo.4543893`) established the benchmark open dataset for S&P 1500 CEO departures. The Chief Index Open Panel complements and extends that work along three dimensions:

1. **Broad issuer coverage**: Covers all SEC-registered issuers (`45,722` active and historical companies), not only S&P 1500 constituents.
2. **Continuous live horizon**: Extends through December 2026 and refreshes continuously from live Form 8-K Item 5.02, DEF 14A, Form 10-K, Form 3/4/5, and Pay-vs-Performance iXBRL disclosures.
3. **Direct filing provenance and entity IDs**: Every row includes a persistent Chief Index Executive ID (`cix_id`), canonical dossier URL, company URL, and primary `provenance_url`.

## File Schemas

### 1. `chiefindex_ceo_tenures_2003_2026.csv`

| Column | Type | Description |
|---|---|---|
| `cix_id` | string | Persistent Chief Index Executive Identifier (`CIX-000001` format). |
| `person_slug` | string | Canonical URL slug on `chiefindex.com/ceo/{slug}`. |
| `full_name` | string | Normalized executive name as disclosed in primary filings. |
| `lifecycle_state` | string | Current status: `sitting`, `former`, `interim`, `exec_chair`, `deceased`, `ceo_elect`, or `outgoing`. |
| `company_slug` | string | Canonical URL slug on `chiefindex.com/company/{slug}`. |
| `company_name` | string | Public company display name. |
| `ticker` | string | Primary stock ticker symbol (blank for delisted issuers without an active ticker). |
| `exchange` | string | Listing exchange code (`NYSE`, `NASDAQ`, `LSE`, `TSX`, etc.). |
| `country_code` | string | ISO 3166-1 alpha-2 issuer country code. |
| `sector` | string | GICS sector classification. |
| `sic_code` | string | 4-digit SEC Standard Industrial Classification code. |
| `sec_cik` | string | 10-digit zero-padded SEC Central Index Key. |
| `lei` | string | 20-character ISO 17442 Legal Entity Identifier (where available). |
| `listing_status` | string | `public` for active public issuers; `delisted` or `historical` for former SEC registrants. |
| `role_code` | string | `CEO`, `CO_CEO`, or `INTERIM_CEO`. |
| `is_current` | boolean | `t` if the tenure is active as of the snapshot date, `f` otherwise. |
| `is_interim` | boolean | `t` for formal interim CEO appointments. |
| `is_co_ceo` | boolean | `t` for co-CEO structures. |
| `start_date` | date | ISO 8601 (`YYYY-MM-DD`) tenure start date (blank if undisclosed in source filing). |
| `end_date` | date | ISO 8601 (`YYYY-MM-DD`) tenure end date (blank if sitting). |
| `start_date_precision` | string | Date precision flag (`exact`, `month`, `year`, `filing_date`). |
| `end_date_precision` | string | Date precision flag (`exact`, `month`, `year`, `filing_date`). |
| `tenure_years` | float | Computed tenure length in years (`0` when start or end bounds are unavailable). |
| `departure_type` | string | Disclosed exit classification where explicitly stated in Form 8-K or proxy statements. |
| `appointment_car_pct` | float | 3-day (`day 0 to +3`) market-adjusted cumulative abnormal return (%) around appointment where verified daily pricing exists. |
| `departure_car_pct` | float | 3-day (`day 0 to +3`) market-adjusted cumulative abnormal return (%) around departure where verified daily pricing exists. |
| `provenance_source` | string | Primary regulatory registry (e.g., `SEC EDGAR`, `Companies House`). |
| `provenance_url` | string | Direct URL to the primary regulatory filing supporting the tenure record. |
| `chiefindex_ceo_url` | string | Live executive dossier URL on Chief Index. |
| `chiefindex_company_url` | string | Live company dossier URL on Chief Index. |

### 2. `chiefindex_companies_crosswalk.csv`

Maps `45,722` companies across `company_slug`, `company_name`, `legal_name`, `ticker`, `exchange`, `country_code`, `sector`, `industry`, `sic_code`, `sec_cik`, `lei`, `listing_status`, and `chiefindex_company_url`.

### 3. `chiefindex_annual_turnover_benchmarks.csv`

Yearly summary (`2006` to `2026` YTD) containing `year`, `total_sec_ceo_exits`, `active_public_issuer_exits`, `interim_exits`, `median_exit_tenure_years`, and `mean_exit_tenure_years`.

### 4. `chiefindex_scheduled_2027_handovers.csv`

Confirmed upcoming CEO transitions disclosed in SEC Form 8-K filings effective `2026-12-31` or later, with market capitalization (`market_cap_usd_billions`), effective dates, and direct SEC `provenance_url`.

## Quality Controls and Known Limitations

- **Zero name-only merges**: Executive identities are reconciled via SEC reporting CIKs (`person_sec_ciks`), company-date overlaps, and proxy cross-checks rather than bare name strings.
- **Role isolation**: Non-CEO statutory officers (CFOs, COOs, General Counsel, directors) are excluded from this CEO tenure release and tracked separately on `https://chiefindex.com/cfo`, `/coo`, and `/directors`.
- **Historical survivorship**: `active_public_issuer_exits` reflects companies still publicly listed as of December 2026; researchers analyzing historical attrition rates should use `total_sec_ceo_exits` across both active and delisted registrants to avoid survivorship bias.
- **Zero private or contact data**: Street addresses, personal phone numbers, and private contact details from Form 4 filings are stripped at ingestion.

## Citation

### APA

Weiskopf, A. (2026). *Chief Index Open Public-Company CEO Tenure and Governance Panel (2003 to 2026)* (Version 2026.4) [Data set]. Chief Index. https://chiefindex.com/research

### BibTeX

```bibtex
@dataset{chiefindex_open_panel_2026,
  author       = {Weiskopf, Amos},
  title        = {Chief Index Open Public-Company CEO Tenure and Governance Panel (2003 to 2026)},
  year         = {2026},
  month        = dec,
  publisher    = {Chief Index},
  version      = {2026.4},
  url          = {https://chiefindex.com/research}
}
```

## Contact and Corrections

Data corrections with primary filing links are logged publicly within 5 business days:
- Corrections: `corrections@chiefindex.com` (https://chiefindex.com/corrections)
- Academic inquiries: `editorial@chiefindex.com` (https://chiefindex.com/academics)
