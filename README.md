# CLE – Big Data & EDW | Weeks 1–6

A NYC Taxi training project aligned to the CLE roadmap's first six sessions. The SQL, Python, testing and modelling code is supplied; execution and real account-based evidence remain necessary.

## Fast start (Windows / Docker Desktop)
Open this extracted folder in VS Code, start Docker Desktop and run in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\start.ps1 -Fetch
```

This explicitly retrieves up to 5,000 real public NYC taxi records from the NYC Open Data API (and the zone lookup), starts an isolated MySQL 8.4 database, runs Weeks 1, 2, 4 and 5, and generates outputs. It installs dependencies inside Docker, not your system. Network is needed for Docker images, dependencies and the REST exercise. No paid services are required. If the API is inaccessible, download the official yellow taxi parquet and zone CSV from the TLC page, save them in `data` as `yellow_trips.parquet` and `taxi_zone_lookup.csv` and run without `-Fetch`. The API task still needs a working public REST endpoint. Never substitute fabricated data. The default sample size is deliberately limited; this is not the entire month. Source files are excluded from Git. A rerun drops and rebuilds this project's own six MySQL tables; do not point it at a production database.

## What to submit
| Week | Deliverable | Actual evidence to retain |
|---|---|---|
| 1 | `week01_sql/` | 13 generated CSV query outputs and local run screenshot |
| 2 | `week02_python/` | raw CSV/JSON/Parquet, clean Parquet, API JSON, ingestion log |
| 3 | `week03_git/` | GitHub URL, actual PR, peer review and conflict resolution |
| 4 | `week04_design/`, `pyproject.toml` | pytest and ruff output |
| 5 | `week05_modelling/` | draw.io star schema, SCD result CSV, summary JSON |
| 6 | `week06_databricks/` | actual catalog, volume upload, SQL results and linked Git folder |

Read `SUBMISSION_CHECKLIST.md` for all 22 tasks and reporting details. For Week 3 follow its README. For Week 6 follow its README. The SQL editor commands are ready to paste. The generated data/output folders are ignored by Git; share selected evidence via a viewable document or authorized Drive folder, or intentionally add only safe small summaries/screenshots to a PR. Do not upload credentials or raw datasets.

## Sources
- NYC TLC: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- NYC Open Data: https://data.cityofnewyork.us/d/irx2-vgm4
- API: https://data.cityofnewyork.us/resource/irx2-vgm4.json
- Zone lookup: https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv

After execution, stop the training database with `docker compose down` (keeps the volume). Use `docker compose down -v` only if you intend to delete the project's database. See logs in `outputs/`. This package was not executed against your MySQL or Databricks account before delivery.
