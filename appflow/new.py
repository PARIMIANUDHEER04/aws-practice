import pandas as pd

# Path to your local Parquet file
file_path = "appflow/-1072852277-2026-11-01T16_20_52"

# Read the parquet file
df = pd.read_parquet(file_path)

# View the first 5 rows and data types
print(df.head())
print(df.info())