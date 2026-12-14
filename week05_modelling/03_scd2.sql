-- Controlled demonstration of a hypothetical zone name change AFTER source trips.
-- Existing fact foreign keys remain unchanged. The change is not a real TLC event.
SET @zone = (SELECT MIN(zone_id) FROM dim_zone WHERE is_current=TRUE);
SET @effective = (SELECT DATE_ADD(MAX(pickup_at),INTERVAL 1 DAY) FROM trips);
START TRANSACTION;
UPDATE dim_zone SET valid_to=@effective,is_current=FALSE WHERE zone_id=@zone AND is_current=TRUE;
INSERT INTO dim_zone(zone_id,borough,zone_name,service_zone,valid_from,valid_to,is_current)
SELECT zone_id,borough,CONCAT(LEFT(zone_name,100),' (SCD demo)'),service_zone,@effective,NULL,TRUE FROM dim_zone WHERE zone_id=@zone AND valid_to=@effective;
COMMIT;
SELECT zone_id,zone_key,zone_name,valid_from,valid_to,is_current FROM dim_zone WHERE zone_id=@zone ORDER BY valid_from;
