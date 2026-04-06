import json
from pathlib import Path

import pandas as pd

from .kafka_io import publish_category_stats



def load_outputs(
    clean_df: pd.DataFrame,
    stats_df: pd.DataFrame,
    output_dir: Path,
    publish_to_kafka: bool = False,
    kafka_bootstrap_servers: str = "localhost:9092",
    kafka_topic: str = "product-category-stats",
) -> dict[str, object]:
    """Write ETL results to files and optionally publish results to Kafka."""
    output_dir.mkdir(parents=True, exist_ok=True)

    cleaned_path = output_dir / "products_cleaned.csv"
    stats_path = output_dir / "category_stats.csv"
    summary_path = output_dir / "run_summary.json"

    clean_df.to_csv(cleaned_path, index=False)
    stats_df.to_csv(stats_path, index=False)

    kafka_messages_published = 0
    if publish_to_kafka:
        kafka_messages_published = publish_category_stats(
            stats_df=stats_df,
            bootstrap_servers=kafka_bootstrap_servers,
            topic=kafka_topic,
        )

    summary = {
        "rows_in_cleaned_data": int(len(clean_df)),
        "categories": stats_df["category"].tolist(),
        "outputs": {
            "products_cleaned": str(cleaned_path),
            "category_stats": str(stats_path),
        },
        "kafka": {
            "enabled": publish_to_kafka,
            "bootstrap_servers": kafka_bootstrap_servers,
            "topic": kafka_topic,
            "messages_published": kafka_messages_published,
        },
    }
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    return {
        "products_cleaned": cleaned_path,
        "category_stats": stats_path,
        "run_summary": summary_path,
        "kafka_messages_published": kafka_messages_published,
    }
