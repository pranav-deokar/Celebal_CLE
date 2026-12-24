# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.window import Window

path = "/Volumes/cle_taxi/training/raw/clean_trips_fixed.parquet"
table = "cle_taxi.training.week08_trips"

df = spark.read.parquet(path)
window = Window.orderBy("pickup_at", "dropoff_at", "pickup_zone")
trips = df.withColumn("trip_id", F.row_number().over(window))
trips.write.format("delta").mode("overwrite").saveAsTable(table)
print("Total records:", spark.table(table).count())
display(spark.sql(f"DESCRIBE HISTORY {table}"))

# COMMAND ----------

current = spark.table(table)
# Simulated correction and new trip for the exercise.
updated = current.filter(F.col("trip_id") == 1) \
    .withColumn("fare_amount", F.col("fare_amount") + 2) \
    .withColumn("total_amount", F.col("total_amount") + 2)
new_id = current.agg(F.max("trip_id")).first()[0] + 1
inserted = current.filter(F.col("trip_id") == 2) \
    .withColumn("trip_id", F.lit(new_id).cast("int"))
corrections = updated.unionByName(inserted)
correction_path = "/Volumes/cle_taxi/training/raw/week08_corrections"
corrections.write.mode("overwrite").parquet(correction_path)
spark.read.parquet(correction_path).createOrReplaceTempView("corrected_trips")

display(spark.sql(f"""
MERGE INTO {table} AS target
USING corrected_trips AS source
ON target.trip_id = source.trip_id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
"""))
print("Records after MERGE:", spark.table(table).count())
display(spark.table(table).filter(F.col("trip_id").isin(1, new_id)))

# COMMAND ----------

version = spark.sql(f"DESCRIBE HISTORY {table} LIMIT 1").first()["version"]
print("Version before deletion:", version)
print("Records before deletion:", spark.table(table).count())

spark.sql(f"DELETE FROM {table} WHERE trip_id = 1").show()
print("Records after deletion:", spark.table(table).count())

display(spark.sql(f"""
SELECT COUNT(*) AS historical_count
FROM {table} VERSION AS OF {version}
"""))
display(spark.sql(f"RESTORE TABLE {table} TO VERSION AS OF {version}"))
print("Records after restoration:", spark.table(table).count())
display(spark.sql(f"DESCRIBE HISTORY {table}"))

# COMMAND ----------

print("Before optimization")
display(spark.sql(f"DESCRIBE DETAIL {table}").select("numFiles", "sizeInBytes"))
display(spark.sql(f"OPTIMIZE {table}"))
print("After optimization")
display(spark.sql(f"DESCRIBE DETAIL {table}").select("numFiles", "sizeInBytes"))
display(spark.sql(f"VACUUM {table} RETAIN 168 HOURS"))
print("Final record count:", spark.table(table).count())
display(spark.sql(f"DESCRIBE HISTORY {table}").select(
    "version", "operation", "operationMetrics"
))
