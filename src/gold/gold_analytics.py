
import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

SILVER_DIR = PROJECT_ROOT / "data" / "silver"
GOLD_DIR = PROJECT_ROOT / "data" / "gold"


def create_gold_analytics():

    print("Starting Gold layer analytics...")

    # Read Silver datasets
    products = pd.read_csv(
        SILVER_DIR / "products_silver.csv"
    )

    reviews = pd.read_csv(
        SILVER_DIR / "reviews_silver.csv"
    )

    # ---------------------------------
    # 1. Product-level review analytics
    # ---------------------------------

    review_metrics = (
        reviews.groupby("product_id")
        .agg(
            review_count=("review_id", "count"),
            average_review_rating=("rating", "mean"),
            positive_reviews=("rating", lambda x: (x >= 4).sum()),
            negative_reviews=("rating", lambda x: (x <= 2).sum())
        )
        .reset_index()
    )

    # Join product information with review metrics
    products_gold = products.merge(
        review_metrics,
        on="product_id",
        how="left"
    )

    # Products without reviews receive zero counts
    products_gold["review_count"] = (
        products_gold["review_count"].fillna(0).astype(int)
    )

    products_gold["positive_reviews"] = (
        products_gold["positive_reviews"].fillna(0).astype(int)
    )

    products_gold["negative_reviews"] = (
        products_gold["negative_reviews"].fillna(0).astype(int)
    )

    # ---------------------------------
    # 2. Category-level analytics
    # ---------------------------------

    category_gold = (
        products_gold.groupby("category")
        .agg(
            total_products=("product_id", "count"),
            average_product_price=("price", "mean"),
            average_product_rating=("rating", "mean"),
            total_stock=("stock", "sum"),
            total_reviews=("review_count", "sum")
        )
        .reset_index()
    )

    # ---------------------------------
    # 3. Save Gold datasets
    # ---------------------------------

    GOLD_DIR.mkdir(parents=True, exist_ok=True)

    products_gold.to_csv(
        GOLD_DIR / "products_gold.csv",
        index=False
    )

    category_gold.to_csv(
        GOLD_DIR / "category_gold.csv",
        index=False
    )

    print("\nGold analytics completed!")

    print("Total products:", len(products_gold))
    print("Total categories:", len(category_gold))

    print("\nProduct analytics saved:")
    print(GOLD_DIR / "products_gold.csv")

    print("\nCategory analytics saved:")
    print(GOLD_DIR / "category_gold.csv")


if __name__ == "__main__":
    create_gold_analytics()

