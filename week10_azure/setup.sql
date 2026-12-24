CREATE TABLE dbo.taxi_trips (
    vendorid INT,
    tpep_pickup_datetime DATETIME2,
    tpep_dropoff_datetime DATETIME2,
    passenger_count FLOAT,
    trip_distance FLOAT,
    ratecodeid FLOAT,
    store_and_fwd_flag VARCHAR(10),
    pulocationid INT,
    dolocationid INT,
    payment_type INT,
    fare_amount FLOAT,
    extra FLOAT,
    mta_tax FLOAT,
    tip_amount FLOAT,
    tolls_amount FLOAT,
    improvement_surcharge FLOAT,
    total_amount FLOAT,
    congestion_surcharge FLOAT,
    airport_fee FLOAT,
    cbd_congestion_fee FLOAT
);

CREATE TABLE dbo.ingestion_config (
    file_name VARCHAR(100) PRIMARY KEY,
    is_active BIT
);
INSERT INTO dbo.ingestion_config VALUES ('raw.csv', 1);
CREATE USER [clepranavadf] FROM EXTERNAL PROVIDER;
GRANT SELECT ON dbo.ingestion_config TO [clepranavadf];
GRANT SELECT, INSERT ON dbo.taxi_trips TO [clepranavadf];
SELECT * FROM dbo.ingestion_config;
