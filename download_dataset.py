import kagglehub
from kagglehub import KaggleDatasetAdapter
import json

# Set the path to the file you'd like to load
file_path = ""

# Load the latest version
df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "rounakbanik/the-movies-dataset",
  file_path,
)

print("First 5 records:")
print(df.head())

# Check available columns
print("\nAvailable columns:", df.columns.tolist())

# Keep only the columns we need
required_columns = ['title', 'year', 'rating', 'Director', 'Votes']
df_filtered = df[required_columns]

# Convert to JSON and save as movies.json
df_filtered.to_json('movies.json', orient='records', indent=2)
print(f"\nDataset saved to movies.json with {len(df_filtered)} records!")