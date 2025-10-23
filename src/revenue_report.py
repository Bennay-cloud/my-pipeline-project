from pyspark.sql import SparkSession
from pyspark.sql.functions import col, date_trunc, sum as _sum

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("NYC Green Taxi Revenue") \
    .getOrCreate()

df = spark.read.parquet('../data/*.parquet')

df = df.withColumn("pickup_date", date_trunc("day", col("lpep_pickup_datetime")))

agg_df = df.groupBy("pickup_date").agg(
    _sum("fare_amount").alias("daily_fare"),
    _sum("total_amount").alias("daily_total")
)

agg_df.show()

agg_df.write.parquet("./output/revenue_report", mode="overwrite")