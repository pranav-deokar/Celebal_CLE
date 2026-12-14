-- Run only AFTER uploading outputs/clean_trips.parquet into the raw volume.
SELECT * FROM read_files('/Volumes/cle_taxi/training/raw/clean_trips.parquet', format => 'parquet') LIMIT 20;
SELECT COUNT(*) AS trip_count, ROUND(SUM(total_amount),2) AS total_revenue FROM read_files('/Volumes/cle_taxi/training/raw/clean_trips.parquet', format => 'parquet');
SELECT pickup_zone, COUNT(*) AS trips FROM read_files('/Volumes/cle_taxi/training/raw/clean_trips.parquet', format => 'parquet') GROUP BY pickup_zone ORDER BY trips DESC LIMIT 10;
