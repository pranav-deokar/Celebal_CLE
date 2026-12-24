# Week 9 - Data Governance Fundamentals

A managed Delta table, `cle_taxi.training.week09_governance`, was created from the Week 8 practice table in Azure Databricks. The initial table contains 4,891 records and 11 columns.

## Tasks and SQL

1. [Groups, GRANT and REVOKE](01_permissions.sql) — account-level groups cle_engineers and cle_analysts; direct SELECT and MODIFY grants, followed by revoking MODIFY from analysts.
2. [Column mask and row filter](02_policies.sql) — restrict fare_amount to engineers and restrict analyst-only users to payment_type = 1.
3. [Ownership, comments and tags](03_metadata.sql) — inspect managed table ownership, set descriptive comments and apply classification tags.
4. Inspect upstream and downstream lineage in Catalog Explorer and document the access matrix.

## Access matrix

| Permission or policy | Engineer group | Analyst group only |
| --- | --- | --- |
| Direct SELECT grant | Yes | Yes |
| Direct MODIFY grant | Yes | No |
| Visible rows | All | payment_type = 1 |
| fare_amount | Original value | NULL |

The matrix describes the configured direct grants and policies on the practice table. The account used for the tests was also the table owner; the exercise did not establish an independent analyst's effective write permissions. The mask protects fare_amount only, not total_amount.

## Observed results

| Engineer membership | Analyst membership | Visible rows | Non-null fares | Payment types |
| --- | --- | ---: | ---: | ---: |
| false | false | 0 | 0 | 0 |
| false | true | 4,040 | 0 | 1 |
| true | true | 4,891 | 4,891 | 4 |

The last run had both memberships active and demonstrates that the engineer condition takes precedence. It is not an engineer-only test. Membership changes took time to become visible to the session.

- [Direct grants](results/table_grants.csv)
- [Access test results](results/access_tests.csv)
- [Table tags](results/table_tags.csv)

These CSVs transcribe the actual Databricks results.

## Lineage and metadata

Catalog Explorer showed `cle_taxi.training.week08_trips` as the upstream table for `week09_governance`. The Week 9 notebook appeared both upstream (creation) and downstream (querying). The table is managed; the logged-in account was shown as owner. The table tags were domain=transportation, classification=restricted and purpose=training.

[Week 9 assignment folder](https://github.com/pranav-deokar/Celebal_CLE/tree/main/week09_governance)
