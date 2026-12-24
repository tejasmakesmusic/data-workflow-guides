# One customer was hiding the problem

A company sells online courses to 121 business customers. Last year's customers are spending 13% more this year, which sounds like growth. Take away one customer and the rest are spending a third less.

![Customers as squares, with and without the biggest one](../../docs/retention.png)

| | Everyone | Without the biggest |
|---|---|---|
| **Expansion:** everything bought ÷ first orders | 3.6× | 2.7× |
| **Net retention:** this year's spend from last year's customers ÷ what they spent last year | 113% | **67%** |
| **Gross retention:** the same, but nobody counts for more than last year | 66% | 59% |
| **Customers kept:** last year's customers who bought again | 71% | 70% |

Expansion still looks healthy after the business has started to shrink. It adds up everything ever bought, so it can't show anyone leaving. That's why it should never be called retention.

## Run it

```bash
pip install -r ../../requirements.txt
python run.py
python -m pytest
```

| File | What it does |
|---|---|
| [make_data.py](make_data.py) | Invents three years of orders |
| [customers.sql](customers.sql) | One row per customer |
| [measures.sql](measures.sql) | The four measures |
| [test_retention.py](test_retention.py) | Checks the sums against an example small enough to do by hand |

Everything is invented. The guide behind it is [Keep growth and retention apart](../../guides/05-growth-and-retention.md).
