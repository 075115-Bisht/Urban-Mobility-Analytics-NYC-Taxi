
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

FOLDER = os.path.join(
    BASE_PATH, "01_Dataset", "Cleaned_CSV"
)

FILES = [
    "cleaned_yellow_taxi_2026-08.csv",
    "cleaned_yellow_taxi_2026-09.csv",
    "cleaned_yellow_taxi_2026-10.csv"
]

for filename in FILES:

    path = os.path.join(FOLDER, filename)

    df = pd.read_csv(path)

    print("\n" + "=" * 60)
    print("VERIFYING:", filename)
    print("=" * 60)

    print("Total records:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Invalid duration:",
          (df["trip_duration_minutes"] <= 0).sum())
    print("Invalid distance:",
          (df["trip_distance"] <= 0).sum())
    print("Negative fare:",
          (df["fare_amount"] < 0).sum())
    print("Negative total:",
          (df["total_amount"] < 0).sum())

print("\nVERIFICATION COMPLETED")
