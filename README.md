# Chief Index Open Public-Company CEO Tenure and Governance Panel

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24875417.svg)](https://doi.org/10.5281/zenodo.24875417)

Primary-filing-sourced open dataset of **37,784 public-company CEO tenures** across **45,722 SEC-registered issuers** (`9,079` active public companies and `36,643` historical/delisted registrants) covering 2003 through December 2026.

- **Zenodo DOI (`v2026.4`)**: https://doi.org/10.5281/zenodo.24875417 (all versions: https://doi.org/10.5281/zenodo.24875416)
- **Canonical research portal**: https://chiefindex.com/research
- **Live continuously updated CSV**: https://chiefindex.com/data/open-academic-panel.csv
- **Methodology**: https://chiefindex.com/methodology
- **CEO Turnover Benchmarks**: https://chiefindex.com/statistics/ceo-turnover
- **Upcoming 8-K Handover Calendar**: https://chiefindex.com/succession-watch
- **License**: Data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); example scripts under MIT.

## What is in this repository

| File | Scope | Description |
|---|---|---|
| `data/chiefindex_annual_turnover_benchmarks.csv` | 2006 to 2026 YTD | Annual SEC CEO exits, active public-issuer exits, interim counts, and median/mean exit tenures. |
| `data/chiefindex_scheduled_2027_handovers.csv` | Dec 2026 to Apr 2027 | Confirmed upcoming CEO handovers already filed via SEC Form 8-K Item 5.02, with primary filing URLs. |
| `data/sample_ceo_tenures_500.csv` | 500 rows | Quick-preview sample of the full tenure schema. |
| **Full Release Archive (`v2026.4`)** | `37,784` tenures + `45,722` companies | Download `chiefindex-open-panel-v2026.4.tar.gz` from [GitHub Releases](https://github.com/amosWeiskopf/chiefindex-open-panel/releases) containing `chiefindex_ceo_tenures_2003_2026.csv` and `chiefindex_companies_crosswalk.csv`. |
| `CODEBOOK.md` | Full schema | Column definitions, provenance rules, quality checks, and relation to Gentry et al. (2021). |
| `examples/` | Python, DuckDB, R | Minimal starter scripts for analyzing tenure distributions, sector turnover, and CIK/CIX joins. |

## Key empirical highlights (`v2026.4`, as of 2026-12-05)

- **100% primary-filing provenance**: Every tenure record links to a primary SEC EDGAR filing or official exchange disclosure (`provenance_url`) alongside persistent Chief Index Executive Identifiers (`CIX-000001`), SEC CIKs, and LEIs.
- **2025 peak vs 2026 cooling**: Active public-issuer CEO exits climbed from `389` in 2016 to `816` in 2025 before cooling to `339` YTD through December 5, 2026, while median departing CEO tenure lengthened from `3.92` years (2025) to `4.48` years (2026).
- **Scheduled New Year handover wave**: Twelve public companies representing `$349.3 billion` in combined market capitalization have already filed Form 8-K Item 5.02 CEO handovers taking effect between December 31, 2026 and April 1, 2027 (including General Dynamics, Waste Management, Dollar General, HP Inc., General Mills, Curtiss-Wright, Clorox, Sirius XM, Erie Indemnity, and Albemarle).

## Quickstart

### Python (pandas)

```bash
python3 examples/quickstart_python.py
```

### DuckDB SQL

```bash
duckdb < examples/quickstart_duckdb.sql
```

### R

```bash
Rscript examples/quickstart_r.R
```

## Citation

If you use this dataset in academic papers, journalism, or software, please include a citation and link to `https://chiefindex.com/research`:

```bibtex
@dataset{chiefindex_open_panel_2026,
  author       = {Weiskopf, Amos},
  title        = {Chief Index Open Public-Company CEO Tenure and Governance Panel (2003 to 2026)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo / Chief Index},
  version      = {2026.4},
  doi          = {10.5281/zenodo.24875417},
  url          = {https://doi.org/10.5281/zenodo.24875417}
}
```

## Corrections

Spot a filing amendment or date discrepancy? Every record carries its primary `provenance_url`. Send corrections with filing URLs to `corrections@chiefindex.com` or via https://chiefindex.com/corrections (logged publicly within 5 business days).

## Open Mirrors and Persistent Identifiers

- Live platform & research hub: [chiefindex.com/research](https://chiefindex.com/research) (9,062 active public companies, 5,756 sitting CEOs, 37,912 sourced tenures)
- Zenodo archival DOI (CC BY 4.0): [10.5281/zenodo.24875417](https://doi.org/10.5281/zenodo.24875417)
- Kaggle public dataset: [kaggle.com/datasets/weiskopf/chief-index-sec-ceo-tenure-panel-2003-to-2026](https://www.kaggle.com/datasets/weiskopf/chief-index-sec-ceo-tenure-panel-2003-to-2026)
- Hugging Face dataset: [huggingface.co/datasets/amoswskpf/chiefindex-open-ceo-panel](https://huggingface.co/datasets/amoswskpf/chiefindex-open-ceo-panel)
- Wikidata entity: [Q142668109](https://www.wikidata.org/wiki/Q142668109)
- Crunchbase organization record: [crunchbase.com/organization/chief-index](https://www.crunchbase.com/organization/chief-index)
- Companion empirical benchmarks dataset (base rates, GICS turnover, Say-vs-Do audits): [github.com/amosWeiskopf/chiefindex-ceo-benchmarks](https://github.com/amosWeiskopf/chiefindex-ceo-benchmarks)
- Bulk CSV exports, Form 8-K succession alerts, Recruiter Pro, and Institutional Data API: [chiefindex.com/pricing](https://chiefindex.com/pricing)
- Harvard Dataverse archival DOI (in curation review): [10.7910/DVN/IXAFRL](https://doi.org/10.7910/DVN/IXAFRL)
- Live embeddable CEO scorecard widget: [chiefindex.com/tools/ceo-scorecard-embed/](https://chiefindex.com/tools/ceo-scorecard-embed/)
- LibHunt open-source index: [libhunt.com/r/chiefindex-open-panel](https://www.libhunt.com/r/chiefindex-open-panel)
