-- Three dimensions and one fact; all zone roles use the same dimension.
CREATE TABLE IF NOT EXISTS dim_date (
 date_key INT PRIMARY KEY, full_date DATE NOT NULL UNIQUE, year_num INT, month_num INT, day_num INT
);
CREATE TABLE IF NOT EXISTS dim_zone (
 zone_key INT AUTO_INCREMENT PRIMARY KEY, zone_id INT NOT NULL,
 borough VARCHAR(60), zone_name VARCHAR(120), service_zone VARCHAR(60),
 valid_from DATETIME NOT NULL, valid_to DATETIME NULL, is_current BOOLEAN NOT NULL,
 UNIQUE(zone_id,valid_from)
);
CREATE TABLE IF NOT EXISTS dim_payment (
 payment_key INT PRIMARY KEY, payment_label VARCHAR(40)
);
CREATE TABLE IF NOT EXISTS fact_trips (
 trip_id BIGINT PRIMARY KEY, date_key INT NOT NULL, pickup_zone_key INT NOT NULL,
 dropoff_zone_key INT NOT NULL, payment_key INT NOT NULL,
 passenger_count INT, trip_distance DECIMAL(12,3), fare_amount DECIMAL(12,2), total_amount DECIMAL(12,2),
 FOREIGN KEY(date_key) REFERENCES dim_date(date_key),
 FOREIGN KEY(pickup_zone_key) REFERENCES dim_zone(zone_key),
 FOREIGN KEY(dropoff_zone_key) REFERENCES dim_zone(zone_key),
 FOREIGN KEY(payment_key) REFERENCES dim_payment(payment_key)
);
