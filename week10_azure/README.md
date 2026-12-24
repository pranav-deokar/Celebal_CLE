# Week 10 - Azure Data Engineering

## Setup
Resource group: CLE_Week10; region: Central India. Azure for Students subscription, monthly budget configured, ADLS Gen2 account with raw and processed containers. SQL Database uses the free serverless tier with overage billing disabled.

## CSV to Parquet
ADF pipeline PL_CSV_To_Parquet reads outputs/raw.csv (uploaded as raw/raw.csv) and writes processed/taxi.parquet. Linked service LS_ADLS uses the factory managed identity. Observed copy metrics are in results.csv.

## SQL ingestion
PL_Taxi_To_SQL uses Lookup_Config to read active file names from dbo.ingestion_config. ForEach_File consumes the Lookup output and passes each file name to DS_Taxi_CSV. Copy_To_SQL inserts into dbo.taxi_trips via LS_Azure_SQL. The final SQL count was 5,000 after clearing a repeated load and rerunning once.

## Failure notification
A separate PL_Failure_Alert_Test pipeline deliberately fails and calls a Consumption Logic App using Web activity on failure. Gmail delivery was verified. Dynamic email fields were delivered as literal expressions; main ingestion pipeline attachment was not verified. No callback URLs, tokens or passwords are committed.

## Files
- setup.sql: table definitions and permissions used for the exercise.
- verify.sql: row count and analytical queries.
- pipeline_configuration.md: reconstruction notes for the ADF and Logic App settings (not an exported deployment).
- results.csv: observed execution metrics.

For repeat runs, clear only the dedicated practice table or implement an idempotent load strategy. Remove the temporary Azure SQL network exception and revoke the Gmail connector access when testing is finished.
