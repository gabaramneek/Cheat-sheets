"""
Pandas for Data Science - Comprehensive Cheat Sheet
Levels: Beginner | Intermediate | Advanced

Note: This file is written as a runnable reference script. Each section uses
clean variable names and inline # comments explaining usage.
"""

import numpy as np
import pandas as pd


# =============================================================================
# LEVEL 1: BEGINNER
# =============================================================================

# --- 1. Creating Series & DataFrames ---
s = pd.Series([10, 20, 30, 40], name='score')              # 1D labeled array
df = pd.DataFrame({                                        # 2D tabular structure from dict
    'id': [1, 2, 3, 4, 5],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'dept': ['Eng', 'Sales', 'Eng', 'HR', 'Sales'],
    'salary': [95000, 72000, 105000, 68000, 78000],
    'years': [4, 2, 6, 3, 5],
})

# --- 2. Reading & Writing Files (I/O) ---
# df_csv = pd.read_csv('data.csv')                         # Read CSV into DataFrame
# df_xl = pd.read_excel('data.xlsx', sheet_name='Sheet1')  # Read Excel sheet
# df_json = pd.read_json('data.json')                      # Read JSON file
# df_pq = pd.read_parquet('data.parquet')                  # Read fast columnar Parquet file
# df.to_csv('out.csv', index=False)                        # Export CSV without row index
# df.to_parquet('out.parquet', index=False)                # Export compressed Parquet

# --- 3. Inspecting Data ---
_ = df.head(3)                                             # First 3 rows (default 5)
_ = df.tail(2)                                             # Last 2 rows (default 5)
_ = df.shape                                               # Tuple: (rows, columns)
_ = df.columns                                             # Column index/names
_ = df.dtypes                                              # Data types per column
# df.info()                                                # Summary: dtypes, non-null counts, memory
_ = df.describe()                                          # Summary stats for numeric columns
_ = df['dept'].value_counts()                              # Frequency count of unique values
_ = df['dept'].nunique()                                   # Number of distinct values

# --- 4. Selecting Columns & Rows ---
col = df['salary']                                         # Single column -> returns Series
cols = df[['name', 'salary']]                              # Multiple columns -> returns DataFrame
row_loc = df.loc[0, 'name']                                # Label-based selection (row 0, 'name')
slice_loc = df.loc[0:2, ['name', 'dept']]                  # .loc slice is INCLUSIVE on both ends
row_iloc = df.iloc[0, 1]                                   # Position-based (0th row, 1st col)
slice_iloc = df.iloc[0:3, 0:2]                             # .iloc slice is EXCLUSIVE on end

# --- 5. Basic Filtering & Sorting ---
high_earners = df[df['salary'] > 75000]                    # Boolean filter: single condition
eng_senior = df[(df['dept'] == 'Eng') & (df['years'] >= 4)]# Multiple conditions: use & | ~ and ()
subset_dept = df[df['dept'].isin(['Eng', 'HR'])]           # Membership test (like SQL IN)
sorted_df = df.sort_values(by=['dept', 'salary'], ascending=[True, False])

# --- 6. Basic Column Operations ---
df = df.copy()                                             # Safe copy to avoid warnings
df['bonus'] = df['salary'] * 0.10                          # Create new column from existing
df['total_comp'] = df['salary'] + df['bonus']              # Vectorized column arithmetic
df_renamed = df.rename(columns={'years': 'tenure'})        # Rename column(s)
df_dropped = df.drop(columns=['bonus'])                    # Drop column(s)


# =============================================================================
# LEVEL 2: INTERMEDIATE
# =============================================================================

# --- 7. Handling Missing Data (NaN / None) ---
df_na = pd.DataFrame({
    'a': [1.0, np.nan, 3.0, 4.0],
    'b': [10.0, 20.0, np.nan, 40.0],
    'c': ['x', 'y', None, 'z'],
})
_ = df_na.isna().sum()                                     # Count missing values per column
dropped_rows = df_na.dropna()                              # Drop rows with any NaN
dropped_sub = df_na.dropna(subset=['a'])                   # Drop only where column 'a' is NaN
filled_const = df_na.fillna({'a': 0, 'c': 'unknown'})      # Fill NaNs with column-specific values
filled_mean = df_na['a'].fillna(df_na['a'].mean())         # Impute numeric NaN with column mean
filled_ffill = df_na.ffill()                               # Forward-fill (great for time series)

# --- 8. String Operations (.str accessor) ---
names_clean = df['name'].str.strip().str.lower()           # Trim whitespace and lowercase
has_a = df['name'].str.contains('a', case=False, na=False) # Substring / regex search
split_first = pd.Series(['Alice Smith', 'Bob Lee']).str.split(' ').str[0]

# --- 9. GroupBy & Aggregation ---
dept_mean = df.groupby('dept')['salary'].mean()            # Mean salary per department
dept_agg = df.groupby('dept').agg(                         # Named multi-metric aggregation
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max'),
    headcount=('id', 'count'),
)
# transform() returns a Series aligned to the original DataFrame length
df['dept_avg_sal'] = df.groupby('dept')['salary'].transform('mean')
df['vs_dept_avg'] = df['salary'] - df['dept_avg_sal']      # Row minus its group mean

# --- 10. Merging, Joining & Concatenating ---
dept_info = pd.DataFrame({
    'dept': ['Eng', 'Sales', 'HR', 'Finance'],
    'location': ['Berlin', 'London', 'Berlin', 'Munich'],
})
merged_inner = pd.merge(df, dept_info, on='dept', how='inner') # SQL INNER JOIN
merged_left = pd.merge(df, dept_info, on='dept', how='left')   # SQL LEFT JOIN
stacked_rows = pd.concat([df.iloc[:2], df.iloc[2:]], axis=0, ignore_index=True)

# --- 11. Reshaping: Pivot Tables & Melt ---
sales = pd.DataFrame({
    'region': ['North', 'North', 'South', 'South'],
    'product': ['A', 'B', 'A', 'B'],
    'revenue': [100, 150, 200, 120],
})
pivoted = sales.pivot_table(                               # Wide format summary table
    index='region', columns='product', values='revenue', aggfunc='sum', fill_value=0
)
melted = pivoted.reset_index().melt(                       # Unpivot wide -> long (tidy) format
    id_vars='region', var_name='product', value_name='revenue'
)

# --- 12. Applying Functions & Deduplication ---
df['band'] = df['salary'].map(                             # Fast element-wise Series mapping
    lambda x: 'High' if x >= 90000 else 'Mid'
)
# Use np.where instead of df.apply(axis=1) whenever possible for speed
df['senior'] = np.where(df['years'] >= 4, True, False)
deduped = df.drop_duplicates(subset=['dept'], keep='first')# Keep first row per department


# =============================================================================
# LEVEL 3: ADVANCED
# =============================================================================

# --- 13. Time Series & Datetime Operations ---
dates = pd.date_range(start='2026-01-01', periods=10, freq='D')
ts = pd.DataFrame({
    'date': dates,
    'value': np.linspace(10, 28, 10) + np.array([0, 2, -1, 3, 1, -2, 4, 0, 2, 1]),
}).set_index('date')

_ = ts.index.year, ts.index.month, ts.index.day_name()     # Extract calendar features
weekly = ts.resample('W').mean()                           # Downsample daily -> weekly mean
ts['lag_1'] = ts['value'].shift(1)                         # Previous day's value (lag feature)
ts['pct_chg'] = ts['value'].pct_change()                   # Day-over-day percent change
ts['roll_3d'] = ts['value'].rolling(window=3).mean()       # 3-day moving average
ts['exp_avg'] = ts['value'].ewm(span=3).mean()             # Exponentially weighted moving avg

# --- 14. Method Chaining & .pipe() / .query() ---
# Clean, readable data pipelines without creating intermediate variables
def add_zscore(data, col):
    return data.assign(**{f'{col}_z': (data[col] - data[col].mean()) / data[col].std()})

pipeline_result = (
    df.query("dept in ['Eng', 'Sales'] and salary >= 70000") # SQL-like string filter
    .assign(sal_per_year=lambda d: d['salary'] / d['years']) # Create column inside chain
    .pipe(add_zscore, col='salary')                          # Apply custom function cleanly
    .sort_values('sal_per_year', ascending=False)
    .reset_index(drop=True)
)

# --- 15. MultiIndex (Hierarchical Indexing) ---
mi_df = df.set_index(['dept', 'name']).sort_index()        # Two-level row index
eng_only = mi_df.loc['Eng']                                # Slice outer index level
# Use pd.IndexSlice for clean multi-level slicing:
idx = pd.IndexSlice
# mi_df.loc[idx['Eng', :], 'salary']

# --- 16. Categorical Data & Memory Optimization ---
df_opt = df.copy()
df_opt['dept'] = df_opt['dept'].astype('category')         # Huge memory savings on repeated text
df_opt['years'] = pd.to_numeric(df_opt['years'], downcast='integer') # Downcast int64 -> int8
_ = df_opt.memory_usage(deep=True).sum()                   # Exact memory footprint in bytes

# --- 17. Window Ranking & Quantile Binning ---
df['sal_rank'] = df.groupby('dept')['salary'].rank(ascending=False, method='dense')
df['sal_quartile'] = pd.qcut(df['salary'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4']) # Equal-size bins
df['age_bin'] = pd.cut(df['years'], bins=[0, 2, 5, 10], labels=['Jr', 'Mid', 'Sr']) # Custom bins

if __name__ == '__main__':
    print("Pandas cheat sheet executed successfully!")
    print(f"Pandas version: {pd.__version__}")
    print("\nPipeline sample output:")
    print(pipeline_result[['name', 'dept', 'salary', 'salary_z']].head())
