"""Compare same-day UTC timestamps from a sanitized lab CSV."""
import csv
import re
from datetime import datetime, timedelta
from pathlib import Path


def timeline(rows):
    records = []
    for row in rows:
        stamp = row["utc"]
        if not re.fullmatch(r"\d{2}:\d{2}:\d{2}\.\d{3}", stamp or ""):
            raise ValueError("Expected HH:MM:SS.mmm in UTC")
        instant = datetime.strptime(stamp, "%H:%M:%S.%f")
        records.append((instant, row))
    records.sort(key=lambda record: record[0])
    for instant, row in records:
        elapsed = (instant - records[0][0]) // timedelta(milliseconds=1)
        yield elapsed, row


if __name__ == "__main__":
    with Path(__file__).with_name("alerts.csv").open(encoding="utf-8", newline="") as stream:
        for offset, alert in timeline(csv.DictReader(stream)):
            print(f"+{offset} ms | {alert['source']} | event {alert['event']} | rule {alert['rule']}")
