-- Create a separate governed practice table from Week 8.
CREATE TABLE IF NOT EXISTS cle_taxi.training.week09_governance
USING DELTA
AS SELECT * FROM cle_taxi.training.week08_trips;

SELECT COUNT(*) AS total_records
FROM cle_taxi.training.week09_governance;

DESCRIBE TABLE cle_taxi.training.week09_governance;

-- Account groups cle_engineers and cle_analysts were created in Settings.
GRANT USE CATALOG ON CATALOG cle_taxi TO `cle_engineers`;
GRANT USE CATALOG ON CATALOG cle_taxi TO `cle_analysts`;
GRANT USE SCHEMA ON SCHEMA cle_taxi.training TO `cle_engineers`;
GRANT USE SCHEMA ON SCHEMA cle_taxi.training TO `cle_analysts`;
GRANT SELECT, MODIFY ON TABLE cle_taxi.training.week09_governance
TO `cle_engineers`;
GRANT SELECT, MODIFY ON TABLE cle_taxi.training.week09_governance
TO `cle_analysts`;
REVOKE MODIFY ON TABLE cle_taxi.training.week09_governance
FROM `cle_analysts`;
SHOW GRANTS ON TABLE cle_taxi.training.week09_governance;
