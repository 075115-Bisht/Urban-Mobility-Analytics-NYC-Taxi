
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

for filename in FILES:

    path = os.path.join(FOLDER, filename)

    print("\n" + "=" * 65)
    print("MONTH-WISE DISTRIBUTION:", filename)
    print("=" * 65)

    df = pd.read_parquet(
        path,
        columns=["tpep_pickup_datetime"]
    )

    pickup = df["tpep_pickup_datetime"]

    print("\nRecords by pickup year and month:")

    monthly_counts = (
        pickup.dt.to_period("M")
        .value_counts()
        .sort_index()
    )

    print(monthly_counts.to_string())

    print("\nRecords before 2026:",
          (pickup.dt.year < 2026).sum())

    print("Records in 2026:",
          (pickup.dt.year == 2026).sum())

    print("Records after 2026:",
          (pickup.dt.year > 2026).sum())

    del df

print("\nMONTH-WISE INSPECTION COMPLETED")
