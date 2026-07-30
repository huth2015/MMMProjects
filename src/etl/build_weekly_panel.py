"""
PySpark ETL: raw channel/date-level spend + KPI logs -> clean weekly panel.
Input:  data/raw/*.csv
Output: data/processed/weekly_panel.parquet
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

def build_spark_session():
    return (
        SparkSession.builder
        .appName("mmm-etl")
        .getOrCreate()
    )

def main():
    spark = build_spark_session()
    # TODO: point at real raw files once simulator/data exists
    # raw = spark.read.csv("data/raw/*.csv", header=True, inferSchema=True)
    # weekly = (
    #     raw
    #     .withColumn("week", F.date_trunc("week", F.col("date")))
    #     .groupBy("week", "channel")
    #     .agg(F.sum("spend").alias("spend"), F.sum("kpi").alias("kpi"))
    # )
    # weekly.write.mode("overwrite").parquet("data/processed/weekly_panel.parquet")
    print("Scaffold ready — implement transforms once raw data exists.")

if __name__ == "__main__":
    main()
