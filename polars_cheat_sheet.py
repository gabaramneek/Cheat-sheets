"""
Polars (High-Performance DataFrame Library) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, Creating & Inspecting DataFrames,
Reading & Writing Files (CSV, Parquet, JSON, Excel), Expressions & Selection
(`select`, `with_columns`, `filter`), Missing Values & Type Casting, GroupBy &
Aggregations, Joins / Concat / Pivoting, Window Functions (`over`), Time Series
& Dynamic GroupBy, and LazyFrames (`scan_*`, Query Optimization, Streaming).

Each section includes its own `import` statements directly inside so you can
copy-paste any block into your project independently.

Note: Most blocks are commented out so the file passes syntax checks cleanly
without requiring `polars` or local data files to execute.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U polars
# Optional Excel support: pip install -U "polars[excel]"
# import polars as pl
# print("Polars version:", pl.__version__)


# =============================================================================
# 2. CREATING & INSPECTING DATAFRAMES
# =============================================================================
# import polars as pl
# from datetime import date

# df = pl.DataFrame({
#     "date": [date(2026, 1, 1), date(2026, 1, 2), date(2026, 1, 3)],
#     "asset": ["Pump A", "Pump B", "Pump A"],
#     "temp_c": [72.5, 88.0, None],
#     "vibration": [2.4, 4.9, 3.1],
# })

# Quick inspection helpers
# print(df.shape)              # (rows, cols)
# print(df.columns)            # Column names
# print(df.dtypes)             # Column data types
# print(df.schema)             # Dict of {col_name: dtype}
# print(df.head(5))            # First 5 rows
# print(df.describe())         # Summary statistics
# print(df.null_count())       # Missing values per column


# =============================================================================
# 3. READING & WRITING FILES (Eager `read_*` & Lazy `scan_*`)
# =============================================================================
# import polars as pl

# --- CSV ---
# df_csv = pl.read_csv("data.csv", try_parse_dates=True)
# df_csv.write_csv("out.csv")

# --- Parquet (recommended: columnar, compressed, preserves dtypes) ---
# df_pq = pl.read_parquet("data.parquet")
# df_pq.write_parquet("out.parquet", compression="zstd")

# --- JSON / NDJSON ---
# df_json = pl.read_json("data.json")
# df_nd = pl.read_ndjson("logs.jsonl")

# --- Excel (requires fastexcel / xlsxwriter) ---
# df_xl = pl.read_excel("report.xlsx", sheet_name="Sheet1")
# df_xl.write_excel("out.xlsx")

# --- Convert to/from Pandas or NumPy ---
# pdf = df.to_pandas()
# arr = df.select(["temp_c", "vibration"]).to_numpy()
# df_from_pd = pl.from_pandas(pdf)


# =============================================================================
# 4. EXPRESSIONS: `select`, `with_columns`, `filter`, `sort`
# =============================================================================
# import polars as pl

# Select specific columns or compute new ones (keeps ONLY listed expressions)
# res = df.select([
#     pl.col("asset"),
#     pl.col("temp_c"),
#     (pl.col("temp_c") * 9 / 5 + 32).alias("temp_f"),
# ])

# Add/overwrite columns while KEEPING all existing columns
# res = df.with_columns([
#     (pl.col("vibration") > 4.0).alias("high_vib"),
#     pl.when(pl.col("temp_c") > 85)
#       .then(pl.lit("ALERT"))
#       .when(pl.col("temp_c") > 75)
#       .then(pl.lit("WARN"))
#       .otherwise(pl.lit("OK"))
#       .alias("status"),
# ])

# Filter rows (combine conditions with & and | inside parentheses)
# hot = df.filter(
#     (pl.col("temp_c") > 70) & (pl.col("asset").is_in(["Pump A", "Pump B"]))
# )

# Sort & deduplicate
# sorted_df = df.sort(["asset", "temp_c"], descending=[False, True])
# unique_assets = df.unique(subset=["asset"], keep="first")


# =============================================================================
# 5. MISSING VALUES, CASTING & STRING / SELECTOR HELPERS
# =============================================================================
# import polars as pl
# import polars.selectors as cs

# Missing values (null vs NaN)
# cleaned = df.with_columns([
#     pl.col("temp_c").fill_null(strategy="forward").alias("temp_ffill"),
#     pl.col("temp_c").fill_null(pl.col("temp_c").mean()).alias("temp_mean_fill"),
# ])
# dropped = df.drop_nulls(subset=["temp_c"])

# Type casting
# casted = df.with_columns([
#     pl.col("temp_c").cast(pl.Float32),
#     pl.col("asset").cast(pl.Categorical),
# ])

# Selectors (operate on all columns of a given type)
# num_scaled = df.with_columns(cs.numeric() * 2)

# String operations (.str namespace)
# str_df = df.with_columns(
#     pl.col("asset").str.to_lowercase().str.replace(" ", "_").alias("asset_slug")
# )


# =============================================================================
# 6. GROUPBY & AGGREGATIONS
# =============================================================================
# import polars as pl

# summary = (
#     df.group_by("asset")
#     .agg([
#         pl.len().alias("row_count"),
#         pl.col("temp_c").mean().alias("avg_temp"),
#         pl.col("vibration").max().alias("max_vib"),
#         pl.col("temp_c").quantile(0.95).alias("p95_temp"),
#     ])
#     .sort("avg_temp", descending=True)
# )


# =============================================================================
# 7. WINDOW FUNCTIONS (`over`) — Compute Group Metrics Without Collapsing Rows
# =============================================================================
# import polars as pl

# df_win = df.with_columns([
#     pl.col("temp_c").mean().over("asset").alias("asset_avg_temp"),
#     (pl.col("temp_c") - pl.col("temp_c").mean().over("asset")).alias("temp_dev"),
#     pl.col("vibration").rank(descending=True).over("asset").alias("vib_rank"),
# ])


# =============================================================================
# 8. JOINS, CONCAT & RESHAPING (Pivot / Unpivot)
# =============================================================================
# import polars as pl

# Joins: "inner", "left", "right", "full", "semi", "anti", "cross"
# joined = df_left.join(df_right, on="asset_id", how="left")

# Stack vertically (rows) or horizontally (cols)
# stacked = pl.concat([df1, df2], how="vertical")

# Wide <-> Long reshaping
# wide = df.pivot(on="asset", index="date", values="temp_c", aggregate_function="mean")
# long = wide.unpivot(index="date", variable_name="asset", value_name="temp_c")


# =============================================================================
# 9. LAZY API (Polars' Superpower: Query Optimization & Larger-Than-RAM)
# =============================================================================
# import polars as pl

# Build a lazy execution plan without reading the whole file into memory
# q = (
#     pl.scan_parquet("large_telemetry.parquet")   # or scan_csv(...)
#     .filter(pl.col("temp_c") > 70)
#     .group_by("asset")
#     .agg(pl.col("vibration").mean().alias("mean_vib"))
#     .sort("mean_vib", descending=True)
# )

# Inspect the optimized query plan
# print(q.explain())

# Execute the query (streaming=True processes data in chunks for low RAM usage)
# result = q.collect(streaming=True)


if __name__ == "__main__":
    print("Polars cheat sheet loaded cleanly (syntax OK)!")
