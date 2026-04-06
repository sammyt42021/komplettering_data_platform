from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"id", "name", "price", "quantity", "category"}


def extract_products(csv_path: Path) -> pd.DataFrame:
    """Load product CSV and validate required columns."""
    df = pd.read_csv(csv_path)

    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        missing_str = ", ".join(sorted(missing))
        raise ValueError(f"Missing required columns: {missing_str}")

    return df
