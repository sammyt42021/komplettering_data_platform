# Komplettering Data Platform - Beginner ETL Scaffold

This scaffold follows the assignment ETL flow from `docs/Komplettering.pdf`:
- `Extract` (ingest): read product data from CSV
- `Transform`: clean/validate and compute statistics
- `Load`: save result files and optionally publish to Kafka

## Project Structure

```
.
├── data/
│   └── products_100.csv
├── docs/
│   ├── Komplettering.pdf
│   └── assignment_notes.md
├── outputs/
│   └── .gitkeep
├── src/
│   └── etl_project/
│       ├── __init__.py
│       ├── api.py
│       ├── extract.py
│       ├── kafka_io.py
│       ├── load.py
│       ├── main.py
│       ├── pipeline.py
│       └── transform.py
├── tests/
│   ├── conftest.py
│   └── test_transform.py
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── .gitignore
```

## Quick Start

1. Create and activate virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install package and dev tools
```bash
pip install -e .[dev]
```

3. Run the ETL pipeline (file outputs)
```bash
etl-run
```

Or run with custom files:
```bash
python -m etl_project.main --input data/products_100.csv --output-dir outputs
```

## Kafka Setup (Local)

1. Start Kafka stack (Zookeeper + Kafka)
```bash
docker compose up -d
```

2. Run ETL and publish transformed stats to Kafka
```bash
python -m etl_project.main --publish-kafka --kafka-bootstrap-servers localhost:9092 --kafka-topic product-category-stats
```

3. Read messages from topic (inside Kafka container)
```bash
docker exec -it dp-kafka kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic product-category-stats \
  --from-beginning
```

4. Stop Kafka stack when done
```bash
docker compose down
```

## Run API (Optional)

After ETL has generated outputs:
```bash
uvicorn etl_project.api:app --reload
```

Useful endpoints:
- `GET /health`
- `GET /stats`

## Expected Output Files

After running the pipeline:
- `outputs/products_cleaned.csv`
- `outputs/category_stats.csv`
- `outputs/run_summary.json`

`run_summary.json` now includes a `kafka` block with publish metadata.

## Run Tests

```bash
pytest -q
```
