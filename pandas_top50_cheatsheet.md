| Command | What it does | Example |
|---|---|---|
| `pd.read_csv` | Load CSV into DataFrame | `df = pd.read_csv('data.csv')` |
| `pd.read_excel` | Load Excel into DataFrame | `df = pd.read_excel('file.xlsx', sheet_name='Sheet1')` |
| `pd.read_parquet` | Load Parquet into DataFrame | `df = pd.read_parquet('file.parquet')` |
| `pd.read_json` | Load JSON into DataFrame | `df = pd.read_json('file.json', lines=True)` |
| `pd.to_datetime` | Convert to datetime dtype | `df['date'] = pd.to_datetime(df['date'])` |
| `pd.to_numeric` | Convert to numeric dtype | `df['x'] = pd.to_numeric(df['x'], errors='coerce')` |
| `pd.cut` | Bin values into equal-width bins | `df['bin'] = pd.cut(df['age'], bins=[0,18,35,60,120])` |
| `pd.qcut` | Bin into quantile-based bins | `df['qbin'] = pd.qcut(df['income'], q=4)` |
| `pd.get_dummies` | One-hot encode categorical | `X = pd.get_dummies(df, columns=['city'])` |
| `pd.concat` | Concatenate along axis | `df_all = pd.concat([df1, df2], axis=0, ignore_index=True)` |
| `pd.merge` | SQL-like join/merge | `dfm = pd.merge(df1, df2, on='id', how='left')` |
| `df.head` | First n rows (default 5) | `df.head(3)` |
| `df.tail` | Last n rows (default 5) | `df.tail(3)` |
| `df.sample` | Random sample of rows | `df.sample(n=10, random_state=42)` |
| `df.info` | Column dtypes & null counts | `df.info()` |
| `df.describe` | Summary stats for numeric cols | `df.describe(include='all')` |
| `df.shape` | Tuple of (rows, cols) | `df.shape` |
| `df.columns` | Index of column names | `df.columns` |
| `df.dtypes` | Data types by column | `df.dtypes` |
| `df.index` | Row index (labels) | `df.index` |
| `df.memory_usage` | Memory usage by column | `df.memory_usage(deep=True)` |
| `df.sort_values` | Sort by column(s) | `df.sort_values(['col1','col2'], ascending=[True, False])` |
| `df.sort_index` | Sort by index | `df.sort_index(ascending=False)` |
| `df.reset_index` | Move index to column & reset | `df.reset_index(drop=True)` |
| `df.set_index` | Set column(s) as index | `df.set_index('id', inplace=True)` |
| `df.rename` | Rename columns or index | `df.rename(columns={'old':'new'}, inplace=True)` |
| `df.drop` | Drop rows/cols by labels | `df.drop(columns=['unneeded'], inplace=True)` |
| `df.dropna` | Remove missing values | `df.dropna(subset=['age'])` |
| `df.fillna` | Fill missing values | `df['age'] = df['age'].fillna(df['age'].median())` |
| `df.isna` | Boolean mask of NaNs | `df['has_na'] = df['age'].isna()` |
| `df.duplicated` | Mark duplicate rows | `df.duplicated(subset=['id'], keep='first')` |
| `df.drop_duplicates` | Remove duplicate rows | `df.drop_duplicates(subset=['id'], keep='last')` |
| `df.astype` | Cast column to dtype | `df['id'] = df['id'].astype('int64')` |
| `df.apply` | Apply function row/column-wise | `df['z'] = df['x'].apply(lambda v: v**2)` |
| `df.map` | Map values of a Series | `df['city_code'] = df['city'].map({'Delhi':1, 'Mumbai':2})` |
| `df.assign` | Add columns without modifying original | `df2 = df.assign(bmi=lambda d: d['w']/((d['h']/100)**2))` |
| `df.eval` | Vectorized expressions | `df.eval('bmi = w / (h/100)**2', inplace=True)` |
| `df.query` | Filter with expression string | `df.query('age >= 18 and city == "Delhi"')` |
| `df.loc` | Label-based selection | `df.loc[df['age']>30, ['name','age']]` |
| `df.iloc` | Integer-position selection | `df.iloc[0:5, 0:3]` |
| `df.at` | Fast scalar set/get by label | `df.at[5, 'age'] = 40` |
| `df.iat` | Fast scalar set/get by position | `df.iat[5, 2] = 3.14` |
| `df.groupby` | Group rows by key(s) | `g = df.groupby('city')` |
| `df.agg` | Aggregate with one or many funcs | `df.groupby('city')['age'].agg(['mean','median'])` |
| `df.transform` | Return indexed-like transform | `df['age_z'] = df.groupby('city')['age'].transform(lambda s: (s-s.mean())/s.std())` |
| `df.pivot` | Reshape long→wide (single agg) | `df.pivot(index='date', columns='city', values='sales')` |
| `df.pivot_table` | Reshape with aggregation | `pd.pivot_table(df, index='date', columns='city', values='sales', aggfunc='sum')` |
| `df.melt` | Wide→long unpivot | `pd.melt(df, id_vars=['id'], var_name='metric', value_name='value')` |
| `df.value_counts` | Frequency counts | `df['city'].value_counts(normalize=True)` |
| `df.corr` | Correlation matrix | `df.corr(numeric_only=True)` |