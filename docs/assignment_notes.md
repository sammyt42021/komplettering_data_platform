# Assignment Notes (from Komplettering.pdf)

Interpreted requirements:
- Build a simple Python ETL program.
- Follow ETL stages clearly:
  - ingest from CSV
  - transform/process the data
  - load (save or send onward)
- Produce statistical results with Python.
- Keep work in a GitHub repo with multiple commits and a short reflection.

Current scaffold implementation:
- Ingest: `extract_products` reads `data/products_100.csv`.
- Transform: `transform_products` cleans data and computes category stats.
- Load:
  - writes CSV/JSON outputs locally, and
  - can publish stats events to Kafka topic `product-category-stats`.
