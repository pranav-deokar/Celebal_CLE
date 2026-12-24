CREATE OR REPLACE FUNCTION cle_taxi.training.mask_fare(fare DOUBLE)
RETURNS DOUBLE
RETURN CASE
    WHEN is_account_group_member('cle_engineers') THEN fare
    ELSE CAST(NULL AS DOUBLE)
END;

CREATE OR REPLACE FUNCTION cle_taxi.training.filter_trips(payment BIGINT)
RETURNS BOOLEAN
RETURN is_account_group_member('cle_engineers')
    OR (is_account_group_member('cle_analysts') AND payment = 1);

ALTER TABLE cle_taxi.training.week09_governance
ALTER COLUMN fare_amount SET MASK cle_taxi.training.mask_fare;

ALTER TABLE cle_taxi.training.week09_governance
SET ROW FILTER cle_taxi.training.filter_trips ON (payment_type);

-- Run after each group membership change has propagated.
SELECT
    is_account_group_member('cle_engineers') AS engineer,
    is_account_group_member('cle_analysts') AS analyst,
    COUNT(*) AS visible_records,
    COUNT(fare_amount) AS unmasked_fares,
    COUNT(DISTINCT payment_type) AS payment_types
FROM cle_taxi.training.week09_governance;
