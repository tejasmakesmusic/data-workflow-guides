# Keep growth and retention apart

Compare customers fairly by age, and see what one big customer is hiding.

> **Working example:** [Four growth measures in SQL, with and without the biggest customer](../examples/retention).

## Start small

Take your growth figure and work it out again without your biggest customer. If the story changes, say so beside the number.

## The problem

A single customer growth figure mixes customers who joined years ago with those who joined last month. Older groups have had more time to buy again, so the blended result says as much about age as about performance.

Names matter too. Cumulative orders divided by the first order is an expansion multiple. Net revenue retention compares recurring revenue from the same customers across two equal periods and includes losses. Calling one the other misleads the reader.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Order history | First order and later orders | Renewals recorded as new customers |
| Revenue by month | Active customers and value | Gaps caused by late billing |
| Customer master | One ID and segment | Aliases, mergers and changing segments |
| Definitions | Formula and exclusions | Same name used for different measures |

## Steps

1. **Define a customer and a first order.** A duplicate name creates a false new cohort.
2. **Freeze cohort membership.** History should not move when a customer later grows.
3. **Calculate age in completed periods.** Cohorts can then be compared at the same age.
4. **Show expansion multiple by age.** It describes the total bought since joining.
5. **Calculate retention separately.** Use equal opening and closing windows and include customers who left.
6. **Test concentration.** One large customer can carry a whole cohort.
7. **Mark small and young cohorts.** Their ratios move sharply.
8. **Put definitions next to results.** Readers should not need to search for the denominator.

```mermaid
flowchart TD
  A[Orders and revenue] --> B[Resolve customer IDs]
  B --> C[Freeze first-order cohort]
  C --> D[Align by age]
  D --> E[Expansion multiple]
  C --> F[Equal comparison windows]
  F --> G[Gross and net retention]
  E --> H[Concentration tests]
  G --> H
  H --> I[Results with definitions]
```

## The rules inside it

- **Expansion multiple.** Cumulative order value divided by first order value. It is gross of churn and grows with age.
- **Net revenue retention.** Revenue this period from customers active in the earlier period, divided by their revenue in that earlier period.
- **Gross revenue retention.** The same comparison, with each customer’s later revenue capped at the earlier level.
- **Customer retention.** Customers still active divided by customers active at the start.
- **Concentration test.** Recalculate after removing the largest customer or cohort.
- **Edge cases.** Paused customers, refunds, mergers, seasonal buying, very small first orders and cohorts with incomplete age.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Expansion and retention in separate blocks |
| Cohort table | Customers and value by age |
| Retention | Gross, net and customer retention |
| Concentration | Results with largest items removed |
| Definitions | Numerator, denominator, window and exclusions |
| Checks | Totals, duplicate IDs and cohort movement |

## Choices, and what they cost

- **Two measures instead of one headline.** It takes more space and avoids a false comparison.
- **Age alignment.** It is fair, but fewer cohorts are available at older ages.
- **Median beside weighted result.** The median shows breadth and the weighted result shows scale.
- **Limits on the summary page.** Readers should see small samples and concentration before they quote a figure.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional online course provider.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| customers | customer\_id, name, segment\_at\_start | text | 160 customers |
| orders | order\_id, customer\_id, order\_date, amount, order\_type | mixed | 1,100 orders, 20 to 2,000 credits |
| revenue | customer\_id, month, amount | mixed | 36 invented months |
| aliases | alias, customer\_id | text | 25 rows |

**Mistakes to plant, so you can see whether the checks work:** duplicate customers, a renewal marked as new, a tiny first order, one dominant customer, refunds, a paused customer and incomplete recent cohorts.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build an Excel cohort analysis for a fictional online course provider. Generate all data and label it SYNTHETIC.

DATA (fixed seed)
- customers: customer_id, name, segment_at_start. 160 rows.
- aliases: alias, customer_id. 25 rows.
- orders: order_id, customer_name, order_date, amount from 20 to 2,000 credits, order_type. 1,100 rows.
- revenue: customer_id, month, amount for 36 invented months.
Plant: duplicate names, renewal marked new, tiny first order, one dominant customer, refunds, paused customer, churned customers and incomplete recent cohorts.

MEASURES
1. Expansion multiple = cumulative order value / first order value. State that it is cumulative and gross of churn.
2. Net revenue retention = current 12-month revenue from customers active in the prior 12 months / their prior 12-month revenue.
3. Gross revenue retention = sum of min(current, prior) by customer / prior revenue.
4. Customer retention = retained customers / customers active in the prior window.
Keep expansion and retention in separate sections. Never label measure 1 as NRR.

ANALYSIS
- Assign each customer once to a first-order quarter and freeze it.
- Compare cohorts at equal age.
- Show weighted, median and customer count.
- Remove the largest customer and largest cohort as tests.
- Grey out incomplete ages and flag cohorts with fewer than 5 customers.

OUTPUT
Tabs: Summary, Cohort table, Retention, Concentration, Definitions, Checks and clean data. Add a heatmap and one age curve. Use formulas where practical and document any Python preparation.

TESTS
- Cohort totals equal clean order totals.
- Each customer belongs to one cohort.
- Gross retention never exceeds 100%.
- Churned customers remain in the denominator.
- A three-customer hand calculation matches the workbook.
Add a plain-language guide to all four measures.
```

[All guides](../README.md#guides)
