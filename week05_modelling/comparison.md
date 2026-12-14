# Normalised versus dimensional model
1. A normalised model separates entities to reduce duplication and update anomalies.
2. Normalised tables typically suit transactional workloads (OLTP).
3. A dimensional model separates measurable facts from descriptive dimensions for analytics (OLAP).
4. Star schemas use fewer joins and make common aggregation queries easier to express.
5. SCD Type 2 preserves historical dimension versions so old facts retain their original context.
