"""Run the whole program and look for emails in everything it writes."""

import shutil
import sys
from pathlib import Path

import pytest
from conftest import GOOD_ROW

import main

PROJECT = Path(main.__file__).parent


@pytest.fixture
def run_program(tmp_path, monkeypatch):
    """Return a function that runs main() in a temporary folder."""
    shutil.copytree(PROJECT / "config", tmp_path / "config")
    monkeypatch.setattr(main, "BASE", tmp_path)
    monkeypatch.setattr(main, "fetch_teams", lambda agent_ids, logger: {})

    def run(path):
        monkeypatch.setattr(sys, "argv", ["main.py", str(path)])
        return main.main()

    return run


def test_no_email_appears_anywhere(run_program, write_csv, tmp_path, capsys):
    split_row = "leo@example.com,5"
    invalid_row = GOOD_ROW.replace("RETURN", "REFUND")
    path = write_csv(GOOD_ROW, split_row, invalid_row)

    assert run_program(path) == 0

    written = capsys.readouterr().out
    for folder in ("output", "logs"):
        for file in (tmp_path / folder).iterdir():
            written += file.read_text(encoding="utf-8")
    assert "KLV-000001" in written
    assert "@" not in written


def test_a_missing_file_ends_with_code_1(run_program, tmp_path, capsys):
    assert run_program(tmp_path / "november.csv") == 1
    assert "november.csv" in capsys.readouterr().out
