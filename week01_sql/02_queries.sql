-- Q01: trips costing more than $25
SELECT trip_id,pickup_at,total_amount FROM trips WHERE total_amount > 25 ORDER BY total_amount DESC LIMIT 20;
-- Q02: trips travelling at least five miles
SELECT trip_id,trip_distance,total_amount FROM trips WHERE trip_distance >= 5 ORDER BY trip_distance DESC LIMIT 20;
-- Q03: trip count by payment type
SELECT payment_type,COUNT(*) AS trips FROM trips GROUP BY payment_type ORDER BY trips DESC;
-- Q04: daily revenue
SELECT DATE(pickup_at) AS trip_date,COUNT(*) AS trips,SUM(total_amount) AS revenue FROM trips GROUP BY DATE(pickup_at) ORDER BY trip_date;
-- Q05: hourly demand
SELECT HOUR(pickup_at) AS pickup_hour,COUNT(*) AS trips FROM trips GROUP BY HOUR(pickup_at) ORDER BY pickup_hour;
-- Q06: pickup boroughs with zone lookup
SELECT z.borough,COUNT(*) AS trips FROM trips t JOIN zones z ON t.pickup_zone=z.zone_id GROUP BY z.borough ORDER BY trips DESC;
-- Q07: pickup and dropoff zone names
SELECT t.trip_id,p.zone_name AS pickup_zone,d.zone_name AS dropoff_zone FROM trips t LEFT JOIN zones p ON t.pickup_zone=p.zone_id LEFT JOIN zones d ON t.dropoff_zone=d.zone_id ORDER BY t.trip_id LIMIT 20;
-- Q08: zones with at least 10 trips
SELECT pickup_zone,COUNT(*) AS trips,AVG(total_amount) AS avg_total FROM trips GROUP BY pickup_zone HAVING COUNT(*) >= 10 ORDER BY trips DESC;
-- Q09: CTE for long rides
WITH long_rides AS (SELECT * FROM trips WHERE trip_distance > 5) SELECT COUNT(*) AS trips,AVG(total_amount) AS avg_total FROM long_rides;
-- Q10: CTE for above-average revenue days
WITH daily AS (SELECT DATE(pickup_at) AS trip_date,SUM(total_amount) AS revenue FROM trips GROUP BY DATE(pickup_at)) SELECT * FROM daily WHERE revenue > (SELECT AVG(revenue) FROM daily) ORDER BY revenue DESC;
