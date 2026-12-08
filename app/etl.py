import os
from datetime import datetime

import psycopg2
import requests

API_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=17.38&longitude=78.48&hourly=temperature_2m&forecast_days=1"
)


def extract():
    """Fetch raw JSON from the weather API."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def transform(data):
    """Pair each timestamp with its temperature and drop missing values."""
    times = data["hourly"]["time"]
    temps = data["hourly"]["temperature_2m"]
    return [(t, temp) for t, temp in zip(times, temps) if temp is not None]


def load(rows):
    """Insert rows into PostgreSQL. Safe to re-run (idempotent)."""
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "weather"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )
    cur = conn.cursor()
    cur.execute(
        """CREATE TABLE IF NOT EXISTS temps (
            ts TIMESTAMP PRIMARY KEY,
            temperature FLOAT
        )"""
    )
    for row in rows:
        cur.execute(
            "INSERT INTO temps (ts, temperature) VALUES (%s, %s) "
            "ON CONFLICT (ts) DO NOTHING",
            row,
        )
    conn.commit()
    cur.close()
    conn.close()
    return len(rows)


if __name__ == "__main__":
    rows = transform(extract())
    print(f"{datetime.now()} Loaded {load(rows)} rows")