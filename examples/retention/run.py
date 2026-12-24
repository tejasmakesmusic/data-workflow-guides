"""Work out four growth measures, then again without the biggest customers."""

import os
from pathlib import Path

import duckdb

HERE = Path(__file__).parent


def build():
    os.chdir(HERE)
    if not (HERE / "data" / "orders.csv").exists():
        import make_data

        make_data.main()
    db = duckdb.connect()
    db.execute((HERE / "customers.sql").read_text())
    return db


def measure(db, without=()):
    return db.execute((HERE / "measures.sql").read_text(), [list(without)]).fetchone()


def biggest(db, count):
    query = "SELECT customer_id FROM customers ORDER BY this_year DESC LIMIT ?"
    return [row[0] for row in db.execute(query, [count]).fetchall()]


def main():
    db = build()
    print(f"{'':<28}{'Expansion':>10}{'Net kept':>10}{'Gross kept':>12}{'Customers':>11}")
    for count, label in [(0, "Everyone"), (1, "Without the biggest"), (5, "Without the biggest five")]:
        expansion, net, gross, kept = measure(db, biggest(db, count))
        print(f"{label:<28}{expansion:>9.1f}x{net:>9.0f}%{gross:>11.0f}%{kept:>10.0f}%")


if __name__ == "__main__":
    main()
