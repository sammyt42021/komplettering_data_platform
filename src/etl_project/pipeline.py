from pathlib import Path

from .extract import extract_products
from .load import load_outputs
from .transform import transform_products



def run_etl(
    input_csv: Path,
    output_dir: Path,
    publish_to_kafka: bool = False,
    kafka_bootstrap_servers: str = "localhost:9092",
    kafka_topic: str = "product-category-stats",
) -> dict[str, object]:
    """Run extract, transform, and load steps end-to-end."""
    raw_df = extract_products(input_csv)
    clean_df, stats_df = transform_products(raw_df)
    return load_outputs(
        clean_df=clean_df,
        stats_df=stats_df,
        output_dir=output_dir,
        publish_to_kafka=publish_to_kafka,
        kafka_bootstrap_servers=kafka_bootstrap_servers,
        kafka_topic=kafka_topic,
    )
