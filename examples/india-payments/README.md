# India's payments, day by day

Six years of UPI, IMPS, FASTag and ATM withdrawals, checked and turned into the
data behind [this dashboard](https://t3jas.com/tools/india-payments/).

The public file starts in June 2020 and ends in July 2026, so it looks complete.
**Twelve months are missing from the middle:** June 2025, then August 2025 to
June 2026. Draw a line through it and nobody would know.

## Run it

```bash
pip install -r requirements.txt
python examples/india-payments/run.py            # use the saved copy
python examples/india-payments/run.py --refresh  # download the latest first
```

## What it does

1. **Load.** One row per day, one row per official monthly total.
2. **Check.** Five checks, each counting problems. If one fails, nothing is written.
3. **Fill, and say so.** A month with no days takes its official UPI total and is
   marked, so the dashboard draws it with stripes. Other payment types stay empty.
4. **Find patterns.** Each day is compared with its own month, because UPI grows
   every year and a plain average would make recent days look special.

The check worth copying is the last one: where both exist, the days must add up
to the official month. They do, in all twelve months I could compare.

## What it shows

- UPI moves 12 times as much money a day as in June 2020.
- People pay almost as often on Sundays, but move 22% less money.
- The first ten days of the month run 20% higher than the 19th to 28th.
- The average UPI payment has shrunk from ₹1,958 to ₹1,260.

## Where it stops being true

- The portal adds days in batches, months apart. This isn't a live feed.
- April 2026 is rounded, because it comes from press reports.
- ATM figures cover the shared network between banks, not every withdrawal.

## Data

- **Daily figures:** Reserve Bank of India, republished by the
  [India Data Portal](https://ckan.indiadataportal.com/dataset/reserve-bank-of-india)
  under the [Open Data Commons Attribution licence](https://opendatacommons.org/licenses/by/1-0/).
- **Monthly totals:** typed in from the Reserve Bank's monthly bulletin and NPCI,
  with the source beside each one in
  [`monthly_totals.csv`](data/monthly_totals.csv).
