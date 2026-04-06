from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException


app = FastAPI(title="Komplettering ETL API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/stats")
def get_stats(output_dir: str = "outputs") -> dict[str, object]:
    """Return transformed category statistics from output CSV."""
    stats_path = Path(output_dir) / "category_stats.csv"

    if not stats_path.exists():
        raise HTTPException(
            status_code=404,
            detail=(
                "category_stats.csv not found. Run the ETL first: "
                "`etl-run` or `python -m etl_project.main`."
            ),
        )

    df = pd.read_csv(stats_path)
    return {
        "rows": int(len(df)),
        "data": df.to_dict(orient="records"),
    }
