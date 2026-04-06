import argparse
from pathlib import Path

from .pipeline import run_etl



def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run product ETL pipeline")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/products_100.csv"),
        help="Path to input CSV file",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Directory for ETL output files",
    )
    parser.add_argument(
        "--publish-kafka",
        action="store_true",
        help="Publish category statistics to Kafka after writing output files.",
    )
    parser.add_argument(
        "--kafka-bootstrap-servers",
        default="localhost:9092",
        help="Kafka bootstrap servers, e.g. localhost:9092",
    )
    parser.add_argument(
        "--kafka-topic",
        default="product-category-stats",
        help="Kafka topic for category statistics events",
    )
    return parser



def main() -> None:
    args = build_parser().parse_args()
    output_paths = run_etl(
        input_csv=args.input,
        output_dir=args.output_dir,
        publish_to_kafka=args.publish_kafka,
        kafka_bootstrap_servers=args.kafka_bootstrap_servers,
        kafka_topic=args.kafka_topic,
    )

    print("ETL finished successfully. Created files:")
    for name, path in output_paths.items():
        print(f"- {name}: {path}")


if __name__ == "__main__":
    main()
