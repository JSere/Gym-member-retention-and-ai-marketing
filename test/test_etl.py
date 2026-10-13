import os
import pandas as pd
import pytest

PROCESSED_DATA_PATH = "data/processed/gym_members_cleaned.csv"

# Test 1: Check if our ETL successfully generated the cleaned file
def test_cleaned_file_exists():
    assert os.path.exists(PROCESSED_DATA_PATH), "The cleaned dataset file does not exist!"

# Test 2: Ensure there are no null values in our primary key (member_id)
def test_no_null_member_ids():
    if os.path.exists(PROCESSED_DATA_PATH):
        df = pd.read_csv(PROCESSED_DATA_PATH)
        assert "member_id" in df.columns, "Column 'member_id' is missing."
        assert df["member_id"].isnull().sum() == 0, "There are null values in member_id!"

# Test 3: Check that the processed dataset is not empty
def test_data_is_not_empty():
    if os.path.exists(PROCESSED_DATA_PATH):
        df = pd.read_csv(PROCESSED_DATA_PATH)
        assert len(df) > 0, "The processed dataframe is empty!"