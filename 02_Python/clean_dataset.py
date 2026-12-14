
import pandas as pd
import os

BASE_PATH = r"C:\Users\ayush\Downloads\BDMA_Team_Project"

INPUT_FOLDER = os.path.join(
    BASE_PATH, "01_Dataset", "Original_Parquet"
)

OUTPUT_FOLDER = os.path.join(
    BASE_PATH, "01_Dataset", "Cleaned_CSV"
)

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

FILES = {
    "yellow_tripdata_2026-08.parquet": "2026-08",
    "yellow_tripdata_2026-09.parquet": "2026-09",
    "yellow_tripdata_2026-10.parquet": "2026-10"
}

SAMPLE_SIZE = 50000

for filename, expected_month in FILES.items():

    print("\n" + "=" * 65)
    print("CLEANING:", filename)
    print("=" * 65)

    path = os.path.join(INPUT_FOLDER, filename)

    df = pd.read_parquet(path)

    original_count = len(df)

    # Keep only records from the expected month
    correct_month = (
        df["tpep_pickup_datetime"].dt.to_period("M").astype(str)
        == expected_month
    )
    df = df[correct_month].copy()

    month_count = len(df)

    # Calculate trip duration in minutes
    df["trip_duration_minutes"] = (
        df["tpep_dropoff_datetime"]
        - df["tpep_pickup_datetime"]
    ).dt.total_seconds() / 60

    # Remove invalid trip durations
    df = df[
        (df["trip_duration_minutes"] > 0)
        & (df["trip_duration_minutes"] <= 1440)
    ].copy()

    # Remove invalid distances
    df = df[df["trip_distance"] > 0].copy()

    # Remove negative fare and total amounts
    df = df[
        (df["fare_amount"] >= 0)
        & (df["total_amount"] >= 0)
    ].copy()

    cleaned_count = len(df)

    # Take a reproducible sample of up to 50,000 records
    sample_count = min(SAMPLE_SIZE, cleaned_count)

    sample_df = df.sample(
        n=sample_count,
        random_state=42
    )

    # Save cleaned sample as CSV
    output_name = (
        "cleaned_yellow_taxi_" + expected_month + ".csv"
    )

    output_path = os.path.join(
        OUTPUT_FOLDER, output_name
    )

    sample_df.to_csv(output_path, index=False)

    print("Original records:", original_count)
    print("Correct-month records:", month_count)
    print("Records after cleaning:", cleaned_count)
    print("Records selected:", sample_count)
    print("Records removed:", original_count - cleaned_count)
    print("Saved file:", output_path)

    del df
    del sample_df

print("\n" + "=" * 65)
print("DATA CLEANING COMPLETED")
print("=" * 65)
