# Pipeline configuration notes

These are reconstruction notes from the exercise, not a live ARM export.

## Connections
- LS_ADLS: Azure Data Lake Storage Gen2, system-assigned managed identity, Storage Blob Data Contributor.
- LS_Azure_SQL: Azure SQL Database v2, system-assigned managed identity, encrypted connection.
- DS_Taxi_CSV: raw container, parameter fileName (String, default raw.csv), filename expression `@dataset().fileName`, first row as header.
- DS_Taxi_Parquet: processed container, taxi.parquet, Snappy.
- DS_SQL_Config: dbo.ingestion_config.
- DS_SQL_Taxi: dbo.taxi_trips.

## PL_CSV_To_Parquet
Copy_CSV_To_Parquet: DS_Taxi_CSV to DS_Taxi_Parquet.

## PL_Taxi_To_SQL
Lookup_Config: DS_SQL_Config, first row only disabled, query:
```sql
SELECT file_name FROM dbo.ingestion_config WHERE is_active = 1;
```
On success -> ForEach_File (sequential), items `@activity('Lookup_Config').output.value`.
Inside loop, Copy_To_SQL: source DS_Taxi_CSV, fileName `@item().file_name`, sink DS_SQL_Taxi, Insert mode.

## PL_Failure_Alert_Test
Test_Failure (Fail activity): CLE_TEST_001, Intentional pipeline failure for CLE testing.
On failure -> Send_Failure_Email (Web activity), POST to private signed Logic App request URL, application/json, secure input/output recommended.
Request body:
```json
{
  "pipelineName": "@{pipeline().Pipeline}",
  "runId": "@{pipeline().RunId}",
  "errorMessage": "Intentional pipeline failure for CLE testing"
}
```
Logic App: Consumption, HTTP request trigger accepting three string fields above, Gmail Send email action. Email delivery verified; dynamic body substitution not resolved. No live callback URL included.
