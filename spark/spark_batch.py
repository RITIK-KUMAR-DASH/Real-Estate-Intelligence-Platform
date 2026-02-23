from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RealEstateBatch") \
    .getOrCreate()

df = spark.read.csv("data/real_estate.csv", header=True, inferSchema=True)

df.groupBy("city").avg("price").show()

df.write.mode("overwrite").parquet("data/output/")