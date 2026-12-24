"""Invent three years of orders for a company that sells online courses. All made up."""

import csv
import random
from pathlib import Path

DATA = Path(__file__).parent / "data"


def main():
    rng = random.Random(21)
    DATA.mkdir(exist_ok=True)
    orders = []

    def order(customer, year, amount):
        month, day = rng.randint(1, 12), rng.randint(1, 28)
        orders.append([customer, f"{year}-{month:02}-{day:02}", round(amount, -2)])

    for n in range(1, 121):
        customer = f"C{n:03}"
        joined = rng.choices([2023, 2024, 2025], [55, 40, 25])[0]
        yearly = rng.lognormvariate(10.6, 0.75)
        for year in range(joined, 2026):
            if year > joined:
                if rng.random() > 0.74:
                    break  # they left
                yearly *= rng.lognormvariate(-0.02, 0.28)
            parts = rng.randint(1, 3)
            for _ in range(parts):
                order(customer, year, max(1000, yearly / parts))

    # One customer who started small and took off
    for year, amounts in {2023: [60_000], 2024: [400_000, 500_000], 2025: [900_000, 1_100_000, 1_050_000]}.items():
        for amount in amounts:
            order("C121", year, amount)

    orders.sort(key=lambda row: row[1])
    with open(DATA / "orders.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["order_id", "customer_id", "ordered_on", "amount"])
        writer.writerows([f"O{n:04}", *row] for n, row in enumerate(orders, 1))


if __name__ == "__main__":
    main()
