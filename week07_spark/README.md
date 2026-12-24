# Week 7 - Spark Fundamentals

The exercises use the cleaned NYC taxi data from Week 6. The notebook was run using PySpark on Azure Databricks Serverless compute.

## Tasks

1. Load the Parquet file into a DataFrame and inspect its schema.
2. Perform ten DataFrame operations using selection, filtering, sorting, aggregation and joins.
3. Rank the top three destinations for each pickup zone using a window function.
4. Inspect the join execution plan and identify shuffle operations.

## Source and data

- [PySpark notebook source](spark_fundamentals.py) (Databricks source format, reconstructed from the executed cells).
- [Cleaned Parquet dataset](../outputs/clean_trips_fixed.parquet).

## Results

| Metric | Result |
| --- | ---: |
| Input records | 4,890 |
| Input columns | 10 |
| DataFrame exercises | 10 |
| Top-N route rows | 227 |

[Zone activity - top 10](results/zone_activity_top10.csv) and [ranked route sample](results/top_routes_sample.csv) contain values transcribed from the actual notebook output shown in Databricks. The latter is a 15-row excerpt, not the complete 227-row result.

Zone 142 had 289 pickups and 123 drop-offs. For pickup zone 4, drop-off zone 79 ranked first with 3 trips and revenue of $34.00.

## Execution plan

The initial adaptive physical plan showed an inner SortMergeJoin, PhotonSort, PhotonGroupingAgg, PhotonShuffleExchangeSource and PhotonShuffleExchangeSink. The shuffle redistributes data across partitions for the grouped counts, and the sorted inputs are joined on zone_id. This observation describes the initial plan displayed by explain(), not a measured final adaptive plan.

## Submission

[Week 7 assignment folder](https://github.com/pranav-deokar/Celebal_CLE/tree/main/week07_spark)
