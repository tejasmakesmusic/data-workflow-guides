"""Break the data on purpose and make sure the right check notices."""

import json
from pathlib import Path

import duckdb
import pytest

HERE = Path(__file__).parent


@pytest.fixture
def db(monkeypatch):
    monkeypatch.chdir(HERE)
    db = duckdb.connect()
    db.execute((HERE / "sql" / "01_load.sql").read_text())
    return db


def problems(db):
    return {name: count for name, count in db.execute((HERE / "sql" / "02_checks.sql").read_text()).fetchall()}


def test_real_data_passes(db):
    assert set(problems(db).values()) == {0}


@pytest.mark.parametrize(
    "damage, check",
    [
        ("INSERT INTO daily SELECT * FROM daily WHERE day = '2024-05-10'", "Each day appears once"),
        ("UPDATE daily SET upi_vol = 0 WHERE day = '2024-05-10'", "No day has zero or missing UPI"),
        ("UPDATE coverage SET days_present = 12 WHERE month = '2024-05-01'", "No month is half there"),
        ("DELETE FROM official WHERE month = '2025-09-01'", "Every month without days has an official total"),
        ("UPDATE daily SET upi_val = upi_val * 1.01 WHERE day = '2024-05-10'", "Daily figures add up to the official month"),
    ],
)
def test_each_check_notices(db, damage, check):
    db.execute(damage)
    assert problems(db)[check] > 0


def test_financial_year_matches_the_bulletin(db):
    """Days plus filled months should equal the bulletin's own total for 2025-26."""
    rows = db.execute((HERE / "sql" / "03_monthly.sql").read_text()).fetchall()
    year = [row for row in rows if "2025-04" <= row[0] <= "2026-03"]
    assert round(sum(row[1] * row[2] for row in year), 2) == 2416168.86
    assert abs(sum(row[1] * row[3] for row in year) - 31423250) < 2


def test_output_lists_the_gaps():
    result = json.loads((HERE / "output" / "payments.json").read_text())
    assert result["runs"][0] == ["2020-06-01", 1826]
    assert sum(1 for month in result["months"] if not month[4]) == 16
