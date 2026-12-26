"""Write requirements to a CSV file."""

import csv
from pathlib import Path

COLUMNS = ["id", "level", "text", "parent_id", "asil"]


def write_csv(rows: list[dict[str, str]], path: str | Path) -> None:
    """Write rows to a UTF-8 CSV file, with an empty cell for each missing key."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS, restval="")
        writer.writeheader()
        writer.writerows(rows)
