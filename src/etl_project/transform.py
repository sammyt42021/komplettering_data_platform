import pandas as pd


def transform_products(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Clean product data and compute category-level statistics."""
    clean = df.copy()

    clean["price"] = pd.to_numeric(clean["price"], errors="coerce")
    clean["quantity"] = pd.to_numeric(clean["quantity"], errors="coerce")

    clean = clean.dropna(subset=["price", "quantity", "category"])
    clean = clean[clean["price"] >= 0]
    clean = clean[clean["quantity"] >= 0]

    clean["category"] = clean["category"].astype(str).str.strip()
    clean["inventory_value"] = clean["price"] * clean["quantity"]

    category_stats = (
        clean.groupby("category", as_index=False)
        .agg(
            products_count=("id", "count"),
            total_quantity=("quantity", "sum"),
            avg_price=("price", "mean"),
            total_inventory_value=("inventory_value", "sum"),
        )
        .sort_values("total_inventory_value", ascending=False)
    )

    category_stats["avg_price"] = category_stats["avg_price"].round(2)
    category_stats["total_inventory_value"] = category_stats[
        "total_inventory_value"
    ].round(2)

    return clean, category_stats
