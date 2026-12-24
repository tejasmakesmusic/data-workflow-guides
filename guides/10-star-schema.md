# Start a dashboard with definitions

Say what one row means and write each measure down once, before drawing a chart.

> **Working example:** [A bike hire shop in SQL, with checks and three numbers done wrong and right](../examples/star-schema).

## Start small

Pick your most argued-about number. Write what is on top, what is underneath and what is left out. Send that to everyone who uses it.

## The problem

Dashboards often start with charts. Then two pages show different values for the same measure because each one filters or divides differently.

The fix comes before the visuals. Someone has to decide what one row means in each table, which table owns each number and what the denominator is for every ratio.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Business questions | What people need to decide | Vague terms such as “active” |
| CRM | Customers and contracts | Duplicate names, missing end dates |
| ERP | Invoices and costs | Different level of detail from the CRM |
| Activity log | Capacity and use | Idle time not recorded |

## Steps

1. **Collect the questions first.** A table nobody needs still has to be maintained.
2. **Write one sentence per table saying what a row is.** Most double counting starts with an unclear grain.
3. **Separate facts from dimensions.** Shared dimensions let measures be compared on the same page.
4. **Define each measure with numerator, denominator, filter and source.** It removes room for private versions.
5. **Generate synthetic data with known answers.** You can test the model before anyone agrees to share real data.
6. **Add validation checks.** Keys, totals and orphan rows are tested on every load.
7. **Prototype the pages.** People give better feedback on a screen than on a specification.

```mermaid
flowchart TD
  A[Business questions] --> B[Measure dictionary]
  B --> C[Grain for each table]
  C --> D[Dimensions]
  C --> E[Facts]
  F[Synthetic generator] --> D
  F --> E
  D --> G[Validation checks]
  E --> G
  G --> H[Prototype dashboard]
  H --> I[Feedback]
  I --> B
```

## The rules inside it

- **Utilisation.** Used capacity divided by available capacity. Idle rows stay in the fact table, otherwise the denominator disappears.
- **Margin.** Revenue less direct cost, using one cost source only.
- **Renewal change.** New rate compared with the rate on the contract it replaced. This needs a link between the two contracts.
- **Ratios.** Always recalculated from totals. Percentages are never averaged.
- **Checks.** Unique keys, no orphan facts, totals equal to source and one row per stated grain.
- **Edge cases.** Contracts spanning periods, customers that change segment, zero denominators and part-month activity.

## What you end up with

| Part | Contents |
| --- | --- |
| Schema workbook | One tab per table with grain, keys and sample rows |
| Data dictionary | Column, type, meaning and allowed values |
| Measure dictionary | Numerator, denominator, filter, source and owner |
| Validation tab | Live checks with pass or fail |
| Synthetic CSV files | Ready to load in a set order |
| Prototype dashboard | Overview, capacity page and contract page |

## Choices, and what they cost

- **Star schema over one wide table.** It takes more setup and prevents repeated values from being summed.
- **Idle rows kept.** The table is larger and utilisation is correct.
- **Prototype outside the BI tool.** It is faster to change. The cost is rebuilding the visuals later.
- **Synthetic data first.** It avoids exposing records but will not reveal every real-world defect.

## Practice data

Invented data only. Label it SYNTHETIC.

| Table | Grain | Key columns | Invented range |
| --- | --- | --- | --- |
| dim\_customer | One row per customer | customer\_id, segment, region | 60 customers, Region 1 to 3 |
| dim\_contract | One row per contract | contract\_id, customer\_id, start\_date, end\_date, renews\_contract\_id | 120 contracts |
| dim\_resource | One row per resource | resource\_id, skill\_group | 50 resources |
| dim\_date | One row per day | date, month, quarter | Two made-up years |
| fact\_activity | Resource and month | available\_hours, used\_hours, contract\_id | 0 to 160 hours |
| fact\_revenue | Contract and month | amount | 200 to 8,000 credits |
| fact\_cost | Resource and month | amount | 150 to 5,000 credits |

**Mistakes to plant, so you can see whether the checks work:** duplicate customers, an orphan contract, a missing renewal link, a zero-hour month, used hours above available hours and a repeated revenue row.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Create a portfolio analytics project with a star schema, a measure dictionary, validation checks and an interactive dashboard. Use only synthetic data you generate. Show SYNTHETIC DATA on every page.

TABLES (fixed seed, two invented years)
- dim_customer: customer_id, customer_name (Client 001 style), segment, region. 60 rows.
- dim_contract: contract_id, customer_id, start_date, end_date, monthly_rate, renews_contract_id. 120 rows.
- dim_resource: resource_id, skill_group, start_date. 50 rows.
- dim_date: date, month, quarter, year.
- fact_activity: resource_id, month, contract_id (blank when idle), available_hours, used_hours.
- fact_revenue: contract_id, month, amount from 200 to 8,000 credits.
- fact_cost: resource_id, month, amount from 150 to 5,000 credits.
Create a clean set and a dirty set. Plant duplicates, orphan keys, missing renewal links, zero-hour months, used above available and a repeated revenue row.

MEASURES
Revenue, direct cost, margin, margin percent, utilisation, idle hours, active contracts, renewal rate, rate change on renewal, top-customer share. For each one document numerator, denominator, filter, source table and behaviour when the denominator is zero.

RULES
- State the grain of each table in one sentence.
- Keep idle rows in fact_activity.
- Recalculate ratios from totals. Never average percentages.
- Use fact_cost as the only cost source.

DELIVERABLES
1. CSV files and a load-order note.
2. Excel workbook with data dictionary, measure dictionary and validation tab.
3. SQL script that creates the tables with keys and constraints.
4. A single-file HTML dashboard with an overview, a capacity page and a contract page, filterable by region and month.
5. A Power BI relationship guide.

TESTS
Keys are unique, no orphan rows remain in the clean set, dashboard totals equal table totals and every planted error is caught in the dirty set.
```

[All guides](../README.md#guides)
