# -------------------------------------------
# Import Required Libraries
# -------------------------------------------
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum, avg

# -------------------------------------------
# Step 1: Create Spark Session
# -------------------------------------------
spark = SparkSession.builder \
    .appName("Sales Big Data Pipeline") \
    .getOrCreate()

print("Spark Session Created")

# -------------------------------------------
# Step 2: Extract - Read Data from S3 Bucket
# -------------------------------------------
df = spark.read.csv(
    "s3a://company-data-2026/sales/sales_data.csv",
    header=True,
    inferSchema=True
)

print("Original Data from S3")
df.show()

# -------------------------------------------
# Step 3: View Dataset Schema
# -------------------------------------------
print("Dataset Schema")
df.printSchema()

# -------------------------------------------
# Step 4: Data Cleaning
# -------------------------------------------
df_clean = df.na.drop()

print("Cleaned Data")
df_clean.show()

# -------------------------------------------
# Step 5: Filter High Sales Transactions
# -------------------------------------------
high_sales = df_clean.filter(col("Sales") > 20000)

print("High Sales Transactions")
high_sales.show()

# -------------------------------------------
# Step 6: Feature Engineering
# Profit Margin = Profit / Sales
# -------------------------------------------
profit_df = high_sales.withColumn(
    "Profit_Margin",
    col("Profit") / col("Sales")
)

print("Data with Profit Margin")
profit_df.show()

# -------------------------------------------
# Step 7: Aggregation by Region
# -------------------------------------------
region_summary = profit_df.groupBy("Region").agg(
    spark_sum("Sales").alias("Total_Sales"),
    avg("Profit").alias("Average_Profit")
)

print("Region Summary")
region_summary.show()

# -------------------------------------------
# Step 8: Spark SQL Query
# -------------------------------------------
profit_df.createOrReplaceTempView("sales_table")

sql_result = spark.sql("""
SELECT Region, Product, SUM(Sales) AS Total_Sales
FROM sales_table
GROUP BY Region, Product
ORDER BY Total_Sales DESC
""")

print("Spark SQL Result")
sql_result.show()

# -------------------------------------------
# Step 9: RDD Example
# -------------------------------------------
numbers_rdd = spark.sparkContext.parallelize([10,20,30,40,50])

mapped_rdd = numbers_rdd.map(lambda x: x * 2)
filtered_rdd = mapped_rdd.filter(lambda x: x > 40)

print("RDD Result")
print(filtered_rdd.collect())

# -------------------------------------------
# Step 10: Spark Actions
# -------------------------------------------
print("Total Rows in Profit Data:", profit_df.count())

# -------------------------------------------
# Step 11: Load Phase (Save Processed Data)
# -------------------------------------------
region_summary.write \
    .mode("overwrite") \
    .parquet("output_sales_summary")

print("Processed Data Saved")

# -------------------------------------------
# Step 12: Stop Spark
# -------------------------------------------
spark.stop()

print("Spark Session Stopped")