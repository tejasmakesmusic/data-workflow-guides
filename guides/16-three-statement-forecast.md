# Build a forecast people can question

Keep every assumption on one sheet and let it flow through profit, balance sheet and cash.

## Start small

Search your forecast for typed numbers inside formulas. Move each one to a single sheet with a note on where it came from.

## The problem

Forecast files often begin as a simple P&L and grow by adding tabs. Assumptions end up in formulas, typed cells and hidden rows. Changing one input requires knowledge of the whole file.

The second problem is trust. A reader cannot tell which numbers are actual, calculated or chosen. The model may balance and still be based on inputs nobody can explain.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Historical statements | Starting position | Different line groupings |
| Latest monthly actuals | Recent run rate | Unusual one-off items |
| Signed contracts | Expected near-term revenue | Missing end dates |
| Headcount plan | Payroll driver | Start dates and pay changes unclear |
| Assumption owners | Reasoning and approval | Values without a source |

## Steps

1. **Agree the purpose and time horizon.** A cash planning model and a long-range model need different detail.
2. **Lock the historical period.** Actuals should not change with a scenario.
3. **Put every driver on one sheet.** Each has a unit, source and owner.
4. **Build revenue from its drivers.** A growth rate alone does not show what must happen.
5. **Link people cost to headcount.** Hiring decisions then affect profit and cash.
6. **Build the balance sheet from movements.** Working capital turns profit into cash timing.
7. **Derive cash from the other two statements.** It should not be typed.
8. **Add checks and scenarios.** Checks test structure and scenarios test assumptions.
9. **Ask someone else to change an input.** It is the best test of usability.

```mermaid
flowchart TD
  A[Historical data] --> D[Model engine]
  B[Single driver sheet] --> D
  C[Scenario selector] --> B
  D --> E[Profit and loss]
  E --> F[Balance sheet]
  E --> G[Cash flow]
  F --> G
  G --> F
  F --> H{Balances?}
  H -->|No| I[Trace first failed period]
  H -->|Yes| J[Outputs]
```

## The rules inside it

- **Revenue.** Opening contracts plus new work less endings, using volume and value drivers.
- **Payroll.** Average headcount times cost, with joining and leaving months.
- **Receivables and payables.** Based on days or on expected payment timing.
- **Fixed assets.** Opening plus additions less depreciation.
- **Cash.** Opening cash plus operating, investing and financing movement.
- **Balance check.** Assets equal liabilities plus equity in every period.
- **Actual or forecast flag.** One switch moves the boundary and updates labels.
- **Edge cases.** Negative cash, loss-making periods, one-off items, circular interest and a part-year hire.

## What you end up with

| Tab | Contents |
| --- | --- |
| Guide | Purpose, colours, units and how to use it |
| Drivers | All inputs with source, owner and scenario |
| Workings | Revenue, people, working capital and assets |
| Profit and loss | Actual and forecast |
| Balance sheet | Actual and forecast |
| Cash flow | Reconciled movement |
| Scenarios | Side-by-side key results |
| Checks | Balance, sign, range and link tests |

## Choices, and what they cost

- **One driver sheet.** It becomes long, so groups and filters matter. Users always know where to go.
- **Moderate detail.** Too little hides the reasoning and too much creates false precision.
- **Source beside each input.** It takes discipline and makes weak assumptions visible.
- **No target-seeking plugs in the public rebuild.** If a desired result does not follow from the inputs, the gap is shown.
- **Separate internal and reader views.** The calculation stays the same while explanation changes.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional repair workshop.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| history | line, year, amount | mixed | 2 invented years, up to 300,000 credits |
| drivers | driver\_id, period, scenario, value, unit, source | mixed | 35 drivers, 3 scenarios |
| roles | role\_id, start\_month, end\_month, monthly\_cost | mixed | 25 roles, 200 to 900 credits |
| contracts | contract\_id, start\_month, end\_month, monthly\_value | mixed | 40 rows, 100 to 2,500 credits |
| assets | asset\_id, cost, life\_months | mixed | 12 rows |

**Mistakes to plant, so you can see whether the checks work:** an unbalanced opening position, a driver with no unit, a hard-coded forecast cell, a leaver still being paid, a sign error and a missing contract end date.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build an Excel three-statement forecast for a fictional repair workshop. Generate all data and label every sheet SYNTHETIC. It is a modelling demonstration, not financial advice.

DATA
- history: two invented years of P&L, balance sheet and cash flow. Values up to 300,000 credits.
- contracts: 40 rows with contract_id, start_month, end_month and monthly_value from 100 to 2,500 credits.
- roles: 25 rows with role_id, start_month, end_month and monthly_cost from 200 to 900 credits.
- assets: 12 rows with cost and life_months.
- drivers: price change, new contracts, renewal rate, payment days, supplier days, overheads, asset spend and funding for LOW, BASE and HIGH.
Plant errors in a separate broken version: opening imbalance, missing unit, hard-coded forecast, leaver still paid, sign error and missing end date.

MODEL
- 36 monthly forecast periods with annual summaries.
- All inputs on Drivers. Each has unit, source, owner_role and comment.
- Input cells blue, formulas black and links green.
- Actual or forecast boundary controlled by one date.
- Revenue from contracts, renewals and new work.
- Payroll from role dates.
- Receivables, payables, assets, debt and equity use opening, movement and closing.
- Cash flow is derived. Avoid circular references.
- No balancing plug.

TABS
Guide, Drivers, Workings, Profit and loss, Balance sheet, Cash flow, Scenarios, Checks.

TESTS
- Balance sheet balances in every month.
- Closing cash equals cash flow.
- Scenario selector changes all three statements.
- Annual values equal monthly totals or closing balances as appropriate.
- No forecast numbers are typed outside Drivers.
- The broken version identifies each planted error.
Include a one-page guide and a dependency map.
```

[All guides](../README.md#guides)
