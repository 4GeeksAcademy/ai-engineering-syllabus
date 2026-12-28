"""Damaged rows, and files that can't be used."""

import pytest
from conftest import GOOD_ROW, HEADER

from loader import InputError, load_rows, load_rules


def test_complete_rows_are_loaded(write_csv):
    rows, skipped = load_rows(write_csv(GOOD_ROW))
    assert [row["ticket_id"] for row in rows] == ["KLV-000001"]
    assert skipped == []


@pytest.mark.parametrize(
    "line, reason",
    [
        ("KLV-000002,2026-10-02,Luna Shoes", "missing_columns"),
        (GOOD_ROW.replace("Return label", "Return, label"), "too_many_columns"),
        (GOOD_ROW + ",", "too_many_columns"),
    ],
)
def test_damaged_rows_are_skipped(write_csv, line, reason):
    rows, skipped = load_rows(write_csv(GOOD_ROW, line))
    assert len(rows) == 1
    assert [(item["line"], item["reason"]) for item in skipped] == [(3, reason)]


def test_a_strange_character_only_loses_its_row(write_csv):
    path = write_csv(GOOD_ROW, GOOD_ROW.replace("Luna", "Peña"), encoding="latin-1")
    rows, skipped = load_rows(path)
    assert len(rows) == 1
    assert skipped[0]["reason"] == "invalid_encoding"


def test_a_missing_file_is_explained(tmp_path):
    with pytest.raises(InputError, match="november.csv"):
        load_rows(tmp_path / "november.csv")


def test_a_missing_column_is_explained(write_csv):
    path = write_csv(GOOD_ROW, header=HEADER.replace("status", "state"))
    with pytest.raises(InputError, match="status"):
        load_rows(path)


def test_a_missing_rule_is_explained(tmp_path):
    path = tmp_path / "rules.yaml"
    path.write_text("valid_categories: [RETURN]\n", encoding="utf-8")
    with pytest.raises(InputError, match="alerts"):
        load_rules(path)
