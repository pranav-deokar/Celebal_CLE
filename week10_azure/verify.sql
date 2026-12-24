SELECT COUNT(*) AS total_records FROM dbo.taxi_trips;
SELECT TOP 10 * FROM dbo.taxi_trips;
SELECT payment_type, COUNT(*) AS total_trips,
       ROUND(AVG(fare_amount), 2) AS avg_fare
FROM dbo.taxi_trips
GROUP BY payment_type;

-- One-time reset used after the duplicate load:
-- TRUNCATE TABLE dbo.taxi_trips;
-- Run the ingestion pipeline once after resetting.
