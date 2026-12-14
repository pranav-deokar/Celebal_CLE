CREATE TABLE IF NOT EXISTS zones (
 zone_id INT PRIMARY KEY, borough VARCHAR(60), zone_name VARCHAR(120), service_zone VARCHAR(60)
);
CREATE TABLE IF NOT EXISTS trips (
 trip_id BIGINT AUTO_INCREMENT PRIMARY KEY,
 pickup_at DATETIME, dropoff_at DATETIME, pickup_zone INT, dropoff_zone INT,
 vendor_id INT, payment_type INT, passenger_count INT,
 trip_distance DECIMAL(12,3), fare_amount DECIMAL(12,2), total_amount DECIMAL(12,2),
 INDEX ix_pickup (pickup_at), INDEX ix_zone (pickup_zone)
);
