# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.window import Window

path = "/Volumes/cle_taxi/training/raw/clean_trips_fixed.parquet"
df = spark.read.parquet(path)
df.printSchema()
print("Total records:", df.count())
print("Total columns:", len(df.columns))
display(df.limit(10))

# COMMAND ----------

# 1. Select required columns
print("1. Selected columns")
df.select("pickup_zone", "trip_distance", "fare_amount").show(5)

# 2. Filter long-distance trips
print("2. Long-distance trips")
df.filter(F.col("trip_distance") > 10).show(5)

# 3. Filter trips by fare
print("3. High-fare trips")
df.filter(F.col("fare_amount") > 50).show(5)

# 4. Sort trips by distance
print("4. Longest trips")
df.orderBy(F.desc("trip_distance")).show(5)

# 5. Count trips by payment type
print("5. Payment type analysis")
df.groupBy("payment_type").count().show()

# 6. Average fare by vendor
print("6. Average fare by vendor")
df.groupBy("vendor_id").agg(
    F.round(F.avg("fare_amount"), 2).alias("average_fare")
).show()

# 7. Revenue by pickup zone
print("7. Revenue by pickup zone")
df.groupBy("pickup_zone").agg(
    F.round(F.sum("total_amount"), 2).alias("revenue")
).orderBy(F.desc("revenue")).show(10)

# 8. Extract pickup hour
print("8. Trips by pickup hour")
df.withColumn("pickup_hour", F.hour("pickup_at")).groupBy("pickup_hour").count().show()

# 9. Distinct pickup and dropoff routes
print("9. Distinct routes")
df.select("pickup_zone", "dropoff_zone").distinct().show(10)

# 10. Join pickup and dropoff statistics
print("10. Zone activity analysis")
pickups = df.groupBy("pickup_zone").agg(
    F.count("*").alias("pickup_count")
).withColumnRenamed("pickup_zone", "zone_id")

dropoffs = df.groupBy("dropoff_zone").agg(
    F.count("*").alias("dropoff_count")
).withColumnRenamed("dropoff_zone", "zone_id")

zone_activity = pickups.hint("merge").join(
    dropoffs.hint("merge"), "zone_id", "inner"
)
zone_activity.orderBy(F.desc("pickup_count")).show(10)

# COMMAND ----------

routes = df.groupBy("pickup_zone", "dropoff_zone").agg(
    F.count("*").alias("trip_count"),
    F.round(F.sum("total_amount"), 2).alias("revenue")
)
window = Window.partitionBy("pickup_zone").orderBy(
    F.desc("trip_count"), F.asc("dropoff_zone")
)
top_routes = routes.withColumn(
    "rank", F.row_number().over(window)
).filter(F.col("rank") <= 3)
display(top_routes.orderBy("pickup_zone", "rank"))

# COMMAND ----------

zone_activity.explain(mode="formatted")
