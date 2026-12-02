
import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

BRONZE_DIR = PROJECT_ROOT / "data" / "bronze"
SILVER_DIR = PROJECT_ROOT / "data" / "silver"


def clean_reviews():

    print("Starting Silver layer review cleaning...")

    # Read Bronze reviews
    input_file = BRONZE_DIR / "reviews_bronze.csv"
    df = pd.read_csv(input_file)

    initial_count = len(df)

    # Remove duplicate review IDs
    df = df.drop_duplicates(
        subset=["review_id"],
        keep="first"
    )

    # Remove missing mandatory fields
    mandatory_columns = [
        "review_id",
        "product_id",
        "rating",
        "review"
    ]

    df = df.dropna(subset=mandatory_columns)

    # Validate ratings between 1 and 5
    df = df[
        (df["rating"] >= 1) &
        (df["rating"] <= 5)
    ]

    # Save cleaned reviews
    SILVER_DIR.mkdir(parents=True, exist_ok=True)

    output_file = SILVER_DIR / "reviews_silver.csv"

    df.to_csv(output_file, index=False)

    print("\nReview cleaning completed!")
    print("Initial records:", initial_count)
    print("Clean records:", len(df))
    print("Removed records:", initial_count - len(df))
    print("Saved to:", output_file)


if __name__ == "__main__":
    clean_reviews()

