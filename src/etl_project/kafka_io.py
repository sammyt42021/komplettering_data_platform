import json
from datetime import datetime, timezone

import pandas as pd



def publish_category_stats(
    stats_df: pd.DataFrame,
    bootstrap_servers: str,
    topic: str,
) -> int:
    """Publish one Kafka message per category stats row.

    Returns the number of published messages.
    """
    try:
        from kafka import KafkaProducer
    except ImportError as exc:
        raise RuntimeError(
            "kafka-python is not installed. Install dependencies with `pip install -e .[dev]` "
            "or `pip install -r requirements.txt`."
        ) from exc

    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        value_serializer=lambda payload: json.dumps(payload).encode("utf-8"),
    )

    count = 0
    emitted_at = datetime.now(timezone.utc).isoformat()
    for row in stats_df.to_dict(orient="records"):
        message = {
            "event_type": "category_stats",
            "emitted_at": emitted_at,
            "payload": row,
        }
        producer.send(topic, value=message)
        count += 1

    producer.flush()
    producer.close()
    return count
