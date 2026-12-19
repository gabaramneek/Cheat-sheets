"""
PySpark (Apache Spark Python API — Distributed Data Processing & ML) - Cheat Sheet
Organized by Workflow: Setup & SparkSession, Reading & Writing Data (CSV, Parquet,
JSON, JDBC), Creating & Inspecting DataFrames, Column Expressions (`select`,
`withColumn`, `filter`, `when`), Missing Values & Type Casting, GroupBy &
Aggregations, Joins & Unions, Window Functions, Spark SQL, UDFs & Pandas UDFs,
and Performance / Writing Best Practices.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require the `pyspark` package or a running JVM/Spark session
are commented out so the file passes syntax checks cleanly and stays safe to keep
alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & SPARKSESSION SETUP
# =============================================================================
# Install: pip install -U pyspark
# Requires Java (JDK 11 or 17) installed and JAVA_HOME configured.
#
# from pyspark.sql import SparkSession
#
# spark = (
#     SparkSession.builder
#     .appName("MaintenanceTelemetryETL")
#     .master("local[*]")                        # Use all local CPU cores; omit on clusters
#     .config("spark.sql.shuffle.partitions", "8")  # Default 200 is too high for small local data
#     .config("spark.driver.memory", "4g")
#     .getOrCreate()
# )
# spark.sparkContext.setLogLevel("WARN")         # Reduce noisy INFO logs
# print("Spark version:", spark.version)
# # spark.stop()                                 # Call at the end of scripts


# =============================================================================
# 2. READING & WRITING DATA (CSV, Parquet, JSON, JDBC)
# =============================================================================
# --- Read ---
# df_csv = (
#     spark.read
#     .option("header", "true")
#     .option("inferSchema", "true")             # For prod, define an explicit StructType
#     .csv("data/telemetry.csv")
# )
# df_pq = spark.read.parquet("data/telemetry.parquet")
# df_json = spark.read.json("data/events.jsonl")

# --- Write ---
# (
#     df_pq.write
#     .mode("overwrite")                         # "overwrite", "append", "ignore", "error"
#     .partitionBy("asset_type")                 # Folder partitioning for fast downstream reads
#     .parquet("output/telemetry_partitioned")
# )
# df_csv.coalesce(1).write.mode("overwrite").option("header", "true").csv("output/single_csv")


# =============================================================================
# 3. CREATING & INSPECTING DATAFRAMES
# =============================================================================
# from pyspark.sql.types import StructType, StructField, StringType, DoubleType, IntegerType
#
# schema = StructType([
#     StructField("asset", StringType(), True),
#     StructField("temp_c", DoubleType(), True),
#     StructField("vibration", DoubleType(), True),
#     StructField("shift", IntegerType(), True),
# ])
#
# data = [
#     ("Pump P-101", 72.4, 2.8, 1),
#     ("Pump P-102", 88.1, 4.9, 2),
#     ("Fan M-201",  None, 1.9, 1),
# ]
# df = spark.createDataFrame(data, schema=schema)
#
# # Inspection helpers
# df.printSchema()
# df.show(5, truncate=False)
# df.describe().show()
# print("Row count:", df.count(), "| Columns:", df.columns)


# =============================================================================
# 4. COLUMN EXPRESSIONS (`select`, `withColumn`, `filter`, `when`, `orderBy`)
# =============================================================================
# from pyspark.sql import functions as F
#
# res = (
#     df
#     .select("asset", "temp_c", "vibration")
#     .withColumn("temp_f", F.col("temp_c") * 9 / 5 + 32)
#     .withColumn(
#         "status",
#         F.when(F.col("temp_c") > 85, "ALERT")
#          .when(F.col("temp_c") > 75, "WARN")
#          .otherwise("OK"),
#     )
#     .filter((F.col("vibration") >= 2.0) & F.col("asset").startswith("Pump"))
#     .orderBy(F.col("temp_c").desc_nulls_last())
# )
# res.show()


# =============================================================================
# 5. MISSING VALUES, DEDUPLICATION, STRINGS & CASTING
# =============================================================================
# from pyspark.sql import functions as F
#
# # Missing values
# df_filled = df.fillna({"temp_c": 70.0, "shift": 1})
# df_dropped = df.dropna(subset=["temp_c"])
#
# # Deduplication
# df_unique = df.dropDuplicates(["asset", "shift"])
#
# # Type casting & string cleanup
# df_clean = (
#     df_filled
#     .withColumn("temp_c", F.col("temp_c").cast("float"))
#     .withColumn("asset_slug", F.lower(F.regexp_replace(F.col("asset"), r"\s+", "_")))
# )


# =============================================================================
# 6. GROUPBY & AGGREGATIONS
# =============================================================================
# from pyspark.sql import functions as F
#
# summary = (
#     df.groupBy("asset")
#     .agg(
#         F.count("*").alias("row_count"),
#         F.round(F.avg("temp_c"), 2).alias("avg_temp"),
#         F.max("vibration").alias("max_vib"),
#         F.percentile_approx("temp_c", 0.95).alias("p95_temp"),
#     )
#     .orderBy(F.desc("avg_temp"))
# )
# summary.show()


# =============================================================================
# 7. JOINS & UNIONS
# =============================================================================
# from pyspark.sql import functions as F
#
# # Join types: "inner", "left", "right", "full", "left_semi", "left_anti", "cross"
# joined = df_readings.join(df_assets, on="asset_id", how="left")
#
# # Broadcast join hint when one DataFrame is small (avoids expensive shuffle)
# fast_joined = df_readings.join(F.broadcast(df_assets), on="asset_id", how="left")
#
# # Union two DataFrames by column name (handles different column ordering)
# combined = df_part1.unionByName(df_part2, allowMissingColumns=True)


# =============================================================================
# 8. WINDOW FUNCTIONS (Compute Metrics Across Groups Without Collapsing Rows)
# =============================================================================
# from pyspark.sql import Window
# from pyspark.sql import functions as F
#
# w_asset = Window.partitionBy("asset").orderBy("recorded_at")
# w_rolling = w_asset.rowsBetween(-2, 0)         # Current row + 2 previous rows
#
# df_win = (
#     df
#     .withColumn("prev_temp", F.lag("temp_c", 1).over(w_asset))
#     .withColumn("rolling_avg_3", F.avg("temp_c").over(w_rolling))
#     .withColumn("vib_rank", F.dense_rank().over(Window.partitionBy("asset").orderBy(F.desc("vibration"))))
# )


# =============================================================================
# 9. SPARK SQL & PANDAS CONVERSION
# =============================================================================
# Register DataFrame as a temporary SQL view
# df.createOrReplaceTempView("telemetry")
#
# sql_df = spark.sql("""
#     SELECT asset, ROUND(AVG(temp_c), 2) AS avg_temp
#     FROM telemetry
#     WHERE temp_c IS NOT NULL
#     GROUP BY asset
#     ORDER BY avg_temp DESC
# """)
# sql_df.show()
#
# # Convert small aggregated results to Pandas (avoid on huge raw DataFrames!)
# pdf = sql_df.toPandas()


# =============================================================================
# 10. PERFORMANCE TIPS & CACHING
# =============================================================================
# df.cache()                                     # Persist in memory across multiple actions
# df.unpersist()                                 # Free memory when done
# df.explain(mode="formatted")                   # Inspect physical execution plan
# # Prefer built-in `pyspark.sql.functions` over Python UDFs (which are slow)
# # Use `repartition(n)` to increase partitions/balance; `coalesce(n)` to reduce without shuffle


if __name__ == "__main__":
    print("PySpark cheat sheet loaded cleanly (syntax OK)!")
