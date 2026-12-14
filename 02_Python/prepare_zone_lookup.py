
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

INPUT_FILE = os.path.join(
    BASE_PATH,
    "01_Dataset",
    "Lookup",
    "taxi_zone_lookup.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_PATH,
    "01_Dataset",
    "Cleaned_CSV",
    "cleaned_taxi_zone_lookup.csv"
)

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("PREPARING TAXI ZONE LOOKUP")
print("=" * 60)

print("Original records:", len(df))

# Remove duplicate Location IDs, if any
df = df.drop_duplicates(
    subset=["LocationID"],
    keep="first"
)

# Handle missing descriptive fields
df["Borough"] = df["Borough"].fillna("Unknown")
df["Zone"] = df["Zone"].fillna("Unknown")
df["service_zone"] = df["service_zone"].fillna("Unknown")

# Ensure LocationID is an integer
df["LocationID"] = df["LocationID"].astype(int)

# Sort by LocationID
df = df.sort_values("LocationID")

# Save cleaned lookup
df.to_csv(OUTPUT_FILE, index=False)

print("Cleaned records:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate Location IDs:",
      df["LocationID"].duplicated().sum())

print("Saved file:", OUTPUT_FILE)

print("\nZONE LOOKUP PREPARATION COMPLETED")
