import os
import numpy as np
import pandas as pd

# Paths for raw input and clean output data
RAW_DATA_PATH = "data/raw/gym_members_raw.csv"
PROCESSED_DATA_PATH = "data/processed/gym_members_cleaned.csv"


def clean_and_enrich_gym_data(input_path: str) -> pd.DataFrame:
    # Check if raw file is actually there before reading
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found at: {input_path}")

    df = pd.read_csv(input_path)

    # Step 1: Fix column names (make them lowercase and use underscores)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Step 2: Ensure we have a unique primary key for each member
    if "member_id" not in df.columns:
        df.insert(0, "member_id", [f"MEM-{i+1:04d}" for i in range(len(df))])

    # Step 3: Drop missing values and duplicates to clean up the dataset
    df = df.dropna().drop_duplicates()

    # Step 4: Map regular workout types to CrossFit terminology
    workout_mapping = {
        "HIIT": "CrossFit WOD",
        "Strength": "Open Gym",
        "Cardio": "Endurance",
        "Yoga": "Mobility",
    }
    if "workout_type" in df.columns:
        df["workout_type"] = df["workout_type"].replace(workout_mapping)

    # Step 5: Apply business logic rule for Churn (low frequency = churned)
    freq_cols = [c for c in df.columns if "frequency" in c]
    if freq_cols:
        df["is_churned"] = np.where(df[freq_cols[0]] <= 2, 1, 0)

    # Make sure the processed folder exists, then save the cleaned CSV
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"[SUCCESS] Clean data saved to '{PROCESSED_DATA_PATH}'.")

    return df


if __name__ == "__main__":
    clean_and_enrich_gym_data(RAW_DATA_PATH)