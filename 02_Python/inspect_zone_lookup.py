
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

FILE = os.path.join(
    BASE_PATH,
    "01_Dataset",
    "Lookup",
    "taxi_zone_lookup.csv"
)

df = pd.read_csv(FILE)

print("=" * 60)
print("TAXI ZONE LOOKUP INSPECTION")
print("=" * 60)

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 10 records:")
print(df.head(10).to_string(index=False))

print("\nMissing values:")
print(df.isnull().sum().to_string())

print("\nDuplicate Location IDs:",
      df["LocationID"].duplicated().sum())

print("\nUnique boroughs:")
print(df["Borough"].unique())

print("\nINSPECTION COMPLETED")
