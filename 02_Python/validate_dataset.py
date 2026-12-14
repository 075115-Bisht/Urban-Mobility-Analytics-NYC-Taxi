
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

FOLDER = os.path.join(
    BASE_PATH, "01_Dataset", "Original_Parquet"
)

FILES = [
    "yellow_tripdata_2026-08.parquet",
    "yellow_tripdata_2026-09.parquet",
    "yellow_tripdata_2026-10.parquet"
]

columns = [
    "VendorID",
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
    "trip_distance",
    "PULocationID",
    "DOLocationID",
    "fare_amount",
    "total_amount"
]

for filename in FILES:

    path = os.path.join(FOLDER, filename)

    print("\n" + "=" * 65)
    print("VALIDATING:", filename)
    print("=" * 65)

    df = pd.read_parquet(path, columns=columns)

    pickup = df["tpep_pickup_datetime"]
    dropoff = df["tpep_dropoff_datetime"]

    duration = (dropoff - pickup).dt.total_seconds() / 60

    print("Total records:", len(df))
    print("Earliest pickup:", pickup.min())
    print("Latest pickup:", pickup.max())

    print("Zero/negative duration:", (duration <= 0).sum())
    print("Negative duration:", (duration < 0).sum())
    print("Duration above 24 hours:", (duration > 1440).sum())

    print("Zero/negative distance:",
          (df["trip_distance"] <= 0).sum())

    print("Negative fare:",
          (df["fare_amount"] < 0).sum())

    print("Negative total amount:",
          (df["total_amount"] < 0).sum())

    print("Missing values:")
    print(df.isnull().sum().to_string())

    del df

print("\nDATA VALIDATION COMPLETED")
