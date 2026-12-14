-- Q11: rank zones by trip count
WITH counts AS (SELECT pickup_zone,COUNT(*) AS trips FROM trips GROUP BY pickup_zone) SELECT pickup_zone,trips,RANK() OVER (ORDER BY trips DESC) AS demand_rank FROM counts;
-- Q12: running daily revenue
WITH daily AS (SELECT DATE(pickup_at) AS trip_date,SUM(total_amount) AS revenue FROM trips GROUP BY DATE(pickup_at)) SELECT trip_date,revenue,SUM(revenue) OVER (ORDER BY trip_date ROWS UNBOUNDED PRECEDING) AS running_revenue FROM daily;
-- Q13: three highest value trips per pickup zone
WITH ranked AS (SELECT trip_id,pickup_zone,total_amount,ROW_NUMBER() OVER(PARTITION BY pickup_zone ORDER BY total_amount DESC,trip_id) AS rn FROM trips) SELECT * FROM ranked WHERE rn<=3 ORDER BY pickup_zone,rn;
