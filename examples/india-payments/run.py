"""Build the India payments dashboard data.

    python run.py             use the saved copy of the data
    python run.py --refresh   download the latest copy first

Stops with an error if any check fails, so a bad file never reaches the dashboard.
"""

import json
import os
import sys
import urllib.request
from datetime import timedelta
from pathlib import Path

import duckdb

HERE = Path(__file__).parent
DATA_URL = (
    "https://ckandev.indiadataportal.com/dataset/eb565ca6-aa06-47fd-9c81-05c7ed6c538b"
    "/resource/1f9367ac-01b0-4c82-83a1-4069d4340667/download/rbi-daily-digital-payments.csv"
)
SYSTEMS = ["upi", "imps", "fastag", "atm"]


def refresh():
    """Download to a temporary name first, so a failed download can't replace a good file."""
    target = HERE / "data" / "daily.csv"
    part = target.with_suffix(".part")
    urllib.request.urlretrieve(DATA_URL, part)
    part.replace(target)


def runs(days):
    """Unbroken stretches of days, as [first day, how many]. Shorter than listing every date."""
    found = []
    for day in days:
        if found and day == found[-1][0] + timedelta(days=found[-1][1]):
            found[-1][1] += 1
        else:
            found.append([day, 1])
    return [[str(first), count] for first, count in found]


def build():
    os.chdir(HERE)
    db = duckdb.connect()
    sql = lambda name: Path("sql", name).read_text()

    db.execute(sql("01_load.sql"))

    checks = db.execute(sql("02_checks.sql")).fetchall()
    for name, problems in checks:
        print(f"{'ok  ' if problems == 0 else 'FAIL'}  {name}" + (f": {problems}" if problems else ""))
    if any(problems for _, problems in checks):
        sys.exit("A check failed, so nothing was written.")

    monthly = db.execute(sql("03_monthly.sql")).fetchall()
    days = db.execute("SELECT * FROM daily ORDER BY day").fetchall()
    result = {
        "months": [
            [month, count, round(volume, 2), round(value, 2), int(has_days), source]
            for month, count, volume, value, has_days, source in monthly
        ],
        "runs": runs([row[0] for row in days]),
        "systems": {
            name: {
                "volume": [row[1 + 2 * i] for row in days],
                "value": [row[2 + 2 * i] for row in days],
            }
            for i, name in enumerate(SYSTEMS)
        },
        "checks": [name for name, _ in checks],
    }
    Path("output/payments.json").write_text(json.dumps(result, separators=(",", ":")))

    missing = sum(1 for row in monthly if not row[4])
    print(f"\n{len(days):,} days, {days[0][0]} to {days[-1][0]}")
    print(f"{len(monthly)} months, {missing} of them from official totals only\n")
    print("100 is the average day of the month")
    print(f"{'':<12}{'payments':>10}{'money':>8}")
    for weekday, payments, money in db.execute(sql("04_patterns.sql")).fetchall():
        print(f"{weekday:<12}{payments:>10.0f}{money:>8.0f}")


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        refresh()
    build()
