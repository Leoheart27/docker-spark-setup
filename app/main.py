from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestCluster") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

data = [("BTC", 60000), ("ETH", 3000)]
df = spark.createDataFrame(data, ["coin", "price"])

df.show()
