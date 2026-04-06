import pandas as pd

from etl_project.transform import transform_products



def test_transform_adds_inventory_value_and_stats() -> None:
    df = pd.DataFrame(
        [
            {"id": 1, "name": "A", "price": 10.0, "quantity": 2, "category": "Food"},
            {"id": 2, "name": "B", "price": 5.0, "quantity": 4, "category": "Food"},
            {"id": 3, "name": "C", "price": 20.0, "quantity": 1, "category": "Home"},
        ]
    )

    clean, stats = transform_products(df)

    assert "inventory_value" in clean.columns
    assert clean.loc[clean["id"] == 1, "inventory_value"].iloc[0] == 20.0

    food_row = stats.loc[stats["category"] == "Food"].iloc[0]
    assert food_row["products_count"] == 2
    assert food_row["total_quantity"] == 6
