
import pandas as pd
from pathlib import Path
from datetime import datetime, timezone


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Raw data directory
DATA_DIR = PROJECT_ROOT / "data"

# Bronze output directory
BRONZE_DIR = DATA_DIR / "bronze"


def ingest_products():
    """Read raw product data and save it to Bronze."""

    file_path = DATA_DIR / "products.csv"

    df = pd.read_csv(file_path)

    df["ingestion_timestamp"] = datetime.now(
        timezone.utc
    ).isoformat()

    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    output_path = BRONZE_DIR / "products_bronze.csv"

    df.to_csv(output_path, index=False)

    print(f"Products ingested: {len(df)}")
    print(f"Saved to: {output_path}")


def ingest_reviews():
    """Read raw review data and save it to Bronze."""

    file_path = DATA_DIR / "reviews.csv"

    df = pd.read_csv(file_path)

    df["ingestion_timestamp"] = datetime.now(
        timezone.utc
    ).isoformat()

    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    output_path = BRONZE_DIR / "reviews_bronze.csv"

    df.to_csv(output_path, index=False)

    print(f"Reviews ingested: {len(df)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    ingest_products()
    ingest_reviews()

