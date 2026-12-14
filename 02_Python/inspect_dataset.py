
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

FOLDER = os.path.join(
    BASE_PATH,
    "01_Dataset",
    "Original_Parquet"
)

print("=" * 60)
print("NYC TLC DATASET INSPECTION")
print("=" * 60)

files = [
    "yellow_tripdata_2026-08.parquet",
    "yellow_tripdata_2026-09.parquet",
    "yellow_tripdata_2026-10.parquet"
]

for filename in files:

    file_path = os.path.join(FOLDER, filename)

    print("\nFILE:", filename)

    if not os.path.exists(file_path):
        print("ERROR: File not found")
        continue

    print("Size (MB):",
          round(os.path.getsize(file_path) / (1024 * 1024), 2))

    df = pd.read_parquet(file_path)

    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head().to_string())

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

    print("\n" + "-" * 60)

print("\nINSPECTION COMPLETED")
