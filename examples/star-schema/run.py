"""Build the star schema, run the checks, then show three numbers done wrong and right."""

import os
from pathlib import Path

import duckdb

HERE = Path(__file__).parent


def build(where=":memory:"):
    os.chdir(HERE)
    if not (HERE / "data" / "hires.csv").exists():
        import make_data

        make_data.main()
    db = duckdb.connect(where)
    db.execute((HERE / "sql" / "01_tables.sql").read_text())
    return db


def ask(db, name):
    return db.execute((HERE / "sql" / f"{name}.sql").read_text()).fetchall()


def main():
    db = build()
    print("Checks")
    for name, problems in ask(db, "02_checks"):
        print(f"  {'ok  ' if problems == 0 else 'FAIL'} {name}" + (f": {problems}" if problems else ""))
    rejected = db.execute("SELECT count(*) FROM rejected_hire").fetchone()[0]
    print(f"  {rejected} hires set aside because nobody knows the bike\n")

    (without, with_idle), = ask(db, "03_utilisation")
    print(f"How busy are the bikes?   {without:.0f}% if you forget idle days, {with_idle:.0f}% really")
    for method, revenue, cost, profit in ask(db, "04_profit"):
        print(f"Profit, {method.lower():<15}  {revenue:>10,.0f} in, {cost:>10,.0f} out, {profit:>11,.0f} left")
    (averages, totals), = ask(db, "05_price")
    print(f"Income per hour           {averages:.2f} as an average of shops, {totals:.2f} from the totals")


if __name__ == "__main__":
    main()
