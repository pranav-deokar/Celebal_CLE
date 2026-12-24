SELECT table_catalog, table_schema, table_name, table_owner, table_type
FROM cle_taxi.information_schema.tables
WHERE table_schema = 'training' AND table_name = 'week09_governance';

COMMENT ON TABLE cle_taxi.training.week09_governance
IS 'NYC Taxi dataset for Unity Catalog governance exercises';

COMMENT ON COLUMN cle_taxi.training.week09_governance.fare_amount
IS 'Trip fare subject to role-based column masking';

ALTER TABLE cle_taxi.training.week09_governance
SET TAGS ('domain' = 'transportation',
          'classification' = 'restricted',
          'purpose' = 'training');

DESCRIBE TABLE EXTENDED cle_taxi.training.week09_governance;

SELECT * FROM cle_taxi.information_schema.column_masks
WHERE table_name = 'week09_governance';

SELECT * FROM cle_taxi.information_schema.row_filters
WHERE table_name = 'week09_governance';

SELECT * FROM cle_taxi.information_schema.table_tags
WHERE table_name = 'week09_governance';

-- Catalog Explorer > cle_taxi > training > week09_governance > Lineage
