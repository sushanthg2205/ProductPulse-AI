
import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

BRONZE_DIR = PROJECT_ROOT / "data" / "bronze"
SILVER_DIR = PROJECT_ROOT / "data" / "silver"


def clean_products():

    print("Starting Silver layer product cleaning...")

    # Read Bronze data
    input_file = BRONZE_DIR / "products_bronze.csv"
    df = pd.read_csv(input_file)

    initial_count = len(df)

    # 1. Remove duplicate product IDs
    df = df.drop_duplicates(
        subset=["product_id"],
        keep="first"
    )

    # 2. Remove missing mandatory fields
    mandatory_columns = [
        "product_id",
        "product_name",
        "category",
        "brand",
        "price",
        "rating",
        "stock"
    ]

    df = df.dropna(subset=mandatory_columns)

    # 3. Validate price
    df = df[df["price"] > 0]

    # 4. Validate rating
    df = df[
        (df["rating"] >= 0) &
        (df["rating"] <= 5)
    ]

    # 5. Validate stock
    df = df[df["stock"] >= 0]

    # Create Silver directory
    SILVER_DIR.mkdir(parents=True, exist_ok=True)

    # Save cleaned data
    output_file = SILVER_DIR / "products_silver.csv"

    df.to_csv(output_file, index=False)

    print("\nSilver cleaning completed!")
    print("Initial records:", initial_count)
    print("Clean records:", len(df))
    print("Removed records:", initial_count - len(df))
    print("Saved to:", output_file)


if __name__ == "__main__":
    clean_products()

