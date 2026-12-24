# Week 8 - Delta Lake Fundamentals

The cleaned NYC Taxi Parquet dataset from Week 6 was used to create a separate managed Delta table in Azure Databricks: `cle_taxi.training.week08_trips`.

## Assignment tasks

1. Create a Delta table and inspect its transaction history.
2. Upsert a correction file using MERGE INTO.
3. Delete a practice record, read an earlier version, and restore that version.
4. Run OPTIMIZE and VACUUM and inspect the changes.

## Implementation

[Databricks notebook source](delta_lake_fundamentals.py) reproduces the executed notebook cells. It uses the [cleaned input dataset](../outputs/clean_trips_fixed.parquet). The correction file contains two simulated changes: a fare correction and an additional trip with a new identifier.

## Results

| Metric | Result |
| --- | ---: |
| Initial records | 4,890 |
| Updated / inserted | 1 / 1 |
| Records after MERGE | 4,891 |
| Records after DELETE | 4,890 |
| Historical count at version 1 | 4,891 |
| Records after RESTORE | 4,891 |
| Files after RESTORE | 3 |
| Table size after RESTORE | 78,017 bytes |
| Files removed from active table by OPTIMIZE | 3 |
| VACUUM deleted files | 0 |
| Final records | 4,891 |

The initial global row-number window generated a single-partition performance warning; execution succeeded. OPTIMIZE rewrote the active data files. The VACUUM operation retained the standard 168-hour retention setting and found no eligible obsolete files. The displayed history contains versions 0 through 8, including two VACUUM start/end pairs.

- [Execution metrics](results/execution_metrics.csv)
- [Delta transaction history](results/transaction_history.csv)

The CSV values are transcribed from the actual Databricks output screenshots, not generated test data.

## Submission

[Week 8 assignment folder](https://github.com/pranav-deokar/Celebal_CLE/tree/main/week08_delta_lake)
