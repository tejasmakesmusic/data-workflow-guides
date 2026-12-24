# One number, three answers

A bike hire shop has a year of data: 120 bikes, 4 shops and about 21,000 hires. Three simple questions each have an easy wrong answer.

![The three questions, each with its wrong and right answer](../../docs/star-schema.png)

| Question | Easy answer | Real answer | What went wrong |
|---|---|---|---|
| How busy are the bikes? | 42% | **19%** | Days when nobody hired a bike were never written down, so they were left out |
| Does the shop make money? | A loss of ₹1.1 crore | **A profit of ₹37.5 lakh** | Each monthly cost was counted once for every hire that month |
| What does an hour bring in? | ₹69 | **₹64** | A small airport shop counted as much as the big ones |

Nothing crashes and no error appears in any of them. The fix each time is to know what one row means before adding anything up.

## Run it

```bash
pip install -r ../../requirements.txt
python run.py
python -m pytest
```

## The tables

```mermaid
erDiagram
  dim_shop ||--o{ dim_bike : keeps
  dim_bike ||--o{ fact_hire : "one row per hire"
  dim_bike ||--o{ fact_bike_day : "one row per bike per day"
  dim_bike ||--o{ fact_cost : "one row per bike per month"
  dim_date ||--o{ fact_bike_day : covers
```

| File | What it does |
|---|---|
| [make_data.py](make_data.py) | Invents the data and plants 46 bad rows: 40 repeats and 6 hires of a bike nobody owns |
| [sql/01_tables.sql](sql/01_tables.sql) | Builds the tables, with one sentence each saying what a row is |
| [sql/02_checks.sql](sql/02_checks.sql) | Eight checks. Every answer should be 0 |
| [sql/03_utilisation.sql](sql/03_utilisation.sql), [04_profit.sql](sql/04_profit.sql), [05_price.sql](sql/05_price.sql) | Each question, done wrong and right |
| [test_star_schema.py](test_star_schema.py) | Breaks each table on purpose and makes sure the right check notices |

Everything is invented, so the method matters more than the numbers. The guide behind it is [Start a dashboard with definitions](../../guides/10-star-schema.md).
