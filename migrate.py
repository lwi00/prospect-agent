"""Release step: create the tables and load the target list. Safe to run again."""

import csv
import os
from pathlib import Path

import psycopg

SCHEMA = """
CREATE TABLE IF NOT EXISTS leads (
    company TEXT PRIMARY KEY,
    industry TEXT, employees INT, city TEXT, country TEXT,
    signal TEXT, contact TEXT, role TEXT,
    score INT, reason TEXT, email_draft TEXT, scored_at TIMESTAMPTZ
);
CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    outcome TEXT,
    started_at TIMESTAMPTZ DEFAULT now()
);
"""


def main() -> None:
    """Create the schema, then insert every target not already in the table."""
    rows = list(csv.DictReader((Path(__file__).parent / "targets.csv").open()))
    with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True) as conn:
        conn.execute(SCHEMA)
        for r in rows:
            conn.execute(
                "INSERT INTO leads (company, industry, employees, city, country, signal, contact, role)"
                " VALUES (%s, %s, %s, %s, %s, %s, %s, %s) ON CONFLICT (company) DO NOTHING",
                (r["company"], r["industry"], int(r["employees"]), r["city"], r["country"],
                 r["signal"], r["contact"], r["role"]),
            )


if __name__ == "__main__":
    main()
