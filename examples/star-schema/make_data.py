"""Invent a year of data for a bike hire shop. Every name and number is made up.

Writes the four files a real shop might hand you to data/, with mistakes planted in them.
"""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).parent / "data"
YEAR = 2025
SHOPS = [("S1", "Riverside"), ("S2", "Old Town"), ("S3", "Station"), ("S4", "Airport")]
TYPES = {  # price per hour in rupees, chance of being hired on a day, typical service cost a month
    "City": (40, 0.46, 450),
    "Electric": (90, 0.62, 1200),
    "Cargo": (140, 0.17, 950),
}


def write(name, header, rows):
    with open(DATA / name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    rng = random.Random(3)
    DATA.mkdir(exist_ok=True)
    days = [date(YEAR, 1, 1) + timedelta(n) for n in range(365)]

    bikes = []
    for n in range(1, 121):
        kind = rng.choices(list(TYPES), [70, 30, 20])[0]
        shop = rng.choices(SHOPS, [40, 30, 38, 12])[0][0]
        bought = days[0] if rng.random() < 0.75 else rng.choice(days[60:270])
        bikes.append((f"B{n:03}", kind, shop, bought.isoformat()))

    hires = []
    for bike, kind, shop, bought in bikes:
        price, chance, _ = TYPES[kind]
        for day in days:
            if day.isoformat() < bought:
                continue
            season = 1.25 if 4 <= day.month <= 9 else 0.7
            weekend = 1.3 if day.weekday() >= 5 else 0.9
            left = 10
            while left > 0 and rng.random() < chance * season * weekend * (0.35 if left < 10 else 1):
                hours = min(left, rng.randint(1, 6))
                left -= hours
                rate = price * (1.6 if shop == "S4" else 1)
                hires.append([bike, day.isoformat(), hours, round(hours * rate, 2)])
    rng.shuffle(hires)
    hires = [[f"H{n:05}", *row] for n, row in enumerate(sorted(hires, key=lambda r: r[1]), 1)]

    costs = []
    for bike, kind, _, bought in bikes:
        for month in range(1, 13):
            if f"{YEAR}-{month:02}" >= bought[:7]:
                costs.append([bike, f"{YEAR}-{month:02}-01", round(TYPES[kind][2] * rng.uniform(0.6, 1.5), 2)])

    # Planted mistakes
    hires += [list(row) for row in rng.sample(hires, 40)]  # the same rows sent twice
    hires += [[f"X{n:05}", "B999", "2025-05-05", 2, 80.0] for n in range(6)]  # a bike nobody owns

    write("shops.csv", ["shop_id", "shop_name"], SHOPS)
    write("bikes.csv", ["bike_id", "bike_type", "shop_id", "bought_on"], bikes)
    write("hires.csv", ["hire_id", "bike_id", "hired_on", "hours", "amount"], hires)
    write("costs.csv", ["bike_id", "month", "amount"], costs)


if __name__ == "__main__":
    main()
