"""Tests for the CSV writer."""

import csv
from pathlib import Path

import pytest

from reqif_to_csv.writer import write_csv


def read_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV file back as a list of dicts."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def test_columns_are_in_the_required_order(tmp_path: Path) -> None:
    """Columns follow CLAUDE.md, whatever the key order of the row."""
    path = tmp_path / "out.csv"
    row = {"asil": "B", "parent_id": "SYS-1", "text": "Text", "level": "SW", "id": "SW-1"}

    write_csv([row], path)

    assert path.read_text(encoding="utf-8").splitlines() == [
        "id,level,text,parent_id,asil",
        "SW-1,SW,Text,SYS-1,B",
    ]


def test_missing_key_becomes_empty_cell(tmp_path: Path) -> None:
    """Keys that a row does not have are written as empty cells."""
    path = tmp_path / "out.csv"

    write_csv([{"id": "SYS-1", "text": "Text"}], path)

    assert read_rows(path) == [
        {"id": "SYS-1", "level": "", "text": "Text", "parent_id": "", "asil": ""}
    ]


@pytest.mark.parametrize(
    "text",
    [
        "The lamp shall blink, then stay on.",
        'The display shall show "Ready".',
        "Die Tür muss größer als die Öffnung sein.",
        'Die Anzeige muss "Tür öffnen", dann "Fertig" zeigen.',
    ],
    ids=["comma", "quotes", "umlauts", "combined"],
)
def test_special_text_survives_round_trip(tmp_path: Path, text: str) -> None:
    """Commas, quotes and umlauts are unchanged after reading back."""
    path = tmp_path / "out.csv"
    row = {"id": "SYS-1", "level": "SYS", "text": text, "parent_id": "", "asil": "A"}

    write_csv([row], path)

    assert read_rows(path) == [row]


def test_unknown_key_raises_value_error(tmp_path: Path) -> None:
    """A key that is not a CSV column is an error, not silently dropped."""
    row = {"id": "SYS-1", "text": "Text", "priority": "high"}

    with pytest.raises(ValueError, match="priority"):
        write_csv([row], tmp_path / "out.csv")
