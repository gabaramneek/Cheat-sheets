"""
Dask (Parallel & Larger-Than-RAM Computing in Python) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, LocalCluster & Distributed Client
(Dashboard), Dask DataFrame (`dask.dataframe` — Pandas-like API), Dask Array
(`dask.array` — NumPy-like API), Dask Bag (`dask.bag` — Unstructured/JSON Data),
Dask Delayed (`@dask.delayed` — Custom Task Graphs), Executing & Persisting
(`.compute()`, `.persist()`, `.visualize()`), Partitioning & Memory Tips,
and Dask-ML / Scikit-Learn Integration.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require the `dask` package, a local cluster, or data files
are commented out so the file passes syntax checks cleanly and stays safe to
keep alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U "dask[complete]"
# Optional Parquet support: pip install -U pyarrow
# import dask
# print("Dask version:", dask.__version__)


# =============================================================================
# 2. LOCAL CLUSTER & DISTRIBUTED CLIENT (With Live Dashboard)
# =============================================================================
# from dask.distributed import Client, LocalCluster

# Start a local multi-worker cluster using your machine's CPU cores
# cluster = LocalCluster(
#     n_workers=4,                   # Number of worker processes
#     threads_per_worker=2,          # Threads per worker (good for NumPy/Arrow ops)
#     memory_limit="2GB",            # Per-worker RAM cap
# )
# client = Client(cluster)
# print("Dask Dashboard:", client.dashboard_link)  # Usually http://127.0.0.1:8787/status

# Or shorthand for default local cluster:
# client = Client()
# # Always close when finished:
# # client.close()
# # cluster.close()


# =============================================================================
# 3. DASK DATAFRAME (`dask.dataframe` — Larger-Than-RAM Pandas)
# =============================================================================
# import dask.dataframe as dd

# Read glob of CSV or Parquet files lazily (does NOT load all data into RAM)
# ddf = dd.read_csv("data/telemetry_*.csv", assume_missing=True)
# ddf = dd.read_parquet("data/telemetry_parquet/")

# Pandas-like operations (all lazy until `.compute()` is called)
# filtered = ddf[ddf["temperature_c"] > 70.0]
# filtered["temp_f"] = filtered["temperature_c"] * 9 / 5 + 32

# GroupBy & aggregation
# summary = (
#     filtered.groupby("asset")
#     .agg({"temperature_c": "mean", "vibration_mm_s": ["mean", "max"]})
# )

# Trigger actual parallel execution and return a pandas DataFrame
# result_pdf = summary.compute()

# Write output directly to partitioned Parquet (no need to pull into RAM!)
# filtered.to_parquet("output/filtered_telemetry/", write_index=False)


# =============================================================================
# 4. DASK ARRAY (`dask.array` — Chunked Larger-Than-RAM NumPy)
# =============================================================================
# import dask.array as da

# Create a chunked array (each chunk is a standard NumPy array in memory)
# x = da.random.normal(loc=0.0, scale=1.0, size=(10000, 10000), chunks=(1000, 1000))

# NumPy-like lazy math operations
# y = (x + x.T) / 2.0
# mean_val = y.mean()
# col_std = y.std(axis=0)

# Inspect chunk structure or compute final result
# print("Chunks:", x.chunks, "| Dtype:", x.dtype)
# result_mean = mean_val.compute()


# =============================================================================
# 5. DASK BAG (`dask.bag` — Unstructured Logs, JSON Lines & Text)
# =============================================================================
# import json
# import dask.bag as db

# Read a glob of newline-delimited JSON (.jsonl) log files lazily
# bag = db.read_text("logs/events_*.jsonl").map(json.loads)

# Filter, transform, and aggregate across files in parallel
# alert_counts = (
#     bag
#     .filter(lambda rec: rec.get("severity") == "HIGH")
#     .pluck("asset")
#     .frequencies()
#     .compute()
# )
# print(alert_counts)

# Convert a clean Dask Bag directly into a Dask DataFrame
# ddf_from_bag = bag.to_dataframe()


# =============================================================================
# 6. DASK DELAYED (`@dask.delayed` — Parallelize Custom Python Functions)
# =============================================================================
# import dask
# from dask import delayed

# @delayed
# def load_and_summarize(filepath: str) -> float:
#     # Any custom Python logic (I/O, parsing, simulation, etc.)
#     return 42.0

# @delayed
# def combine(results: list) -> float:
#     return sum(results) / len(results)

# Build the task graph lazily (executes nothing yet)
# files = [f"part_{i}.csv" for i in range(8)]
# tasks = [load_and_summarize(f) for f in files]
# total_task = combine(tasks)

# Run the graph in parallel
# final_value = total_task.compute()


# =============================================================================
# 7. EXECUTION HELPERS (`.compute()`, `.persist()`, `.visualize()`)
# =============================================================================
# import dask

# Compute multiple lazy objects together in ONE shared pass (avoids duplicate reads!)
# mean_t, max_v = dask.compute(ddf["temperature_c"].mean(), ddf["vibration_mm_s"].max())

# Persist intermediate results in worker RAM when reusing them multiple times
# ddf_cached = filtered.persist()

# Visualize the DAG task graph (requires `graphviz` installed)
# total_task.visualize(filename="task_graph.png")


# =============================================================================
# 8. PARTITIONING & PERFORMANCE BEST PRACTICES
# =============================================================================
# import dask.dataframe as dd

# Rule of thumb: target ~100 MB per partition (not too tiny, not too huge)
# print("Number of partitions:", ddf.npartitions)

# Repartition if you have too many tiny files or skewed partitions
# ddf_rep = ddf.repartition(npartitions=8)
# ddf_rep = ddf.repartition(partition_size="100MB")

# Tips:
# - Prefer Parquet over CSV (column pruning + faster parallel reads)
# - Filter rows & select needed columns EARLY before calling .compute()
# - Avoid calling .compute() inside a Python loop; batch with dask.compute(...)
# - For small datasets that fit easily in RAM, plain pandas or Polars is faster


if __name__ == "__main__":
    print("Dask cheat sheet loaded cleanly (syntax OK)!")
