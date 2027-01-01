import csv
import json
from pathlib import Path


def csv_to_json(csv_path: str | Path) -> str:
    """Read a CSV file and return its rows as a JSON array of objects."""
    with open(csv_path, "r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    return json.dumps(rows, indent=2)
