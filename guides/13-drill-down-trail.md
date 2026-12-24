# Drill into a number and keep the trail

Click from a total to the records behind it, and get the path written down.

## Start small

Next time someone asks what's behind a number, write down each filter you used. That's your first saved path.

## The problem

Review meetings often circle around one question: what is behind this number? A normal dashboard shows several charts and leaves the reader to connect them.

Even when someone finds the answer, the path is lost. The next person starts again and may filter in a different order.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Performance table | Revenue and margin by customer and month | Duplicate customer records |
| Open contracts | Future contracted value | Different names from the customer list |
| Pipeline | Possible future value and stage | Stale stages |
| Notes | Reasons for major changes | No link to an ID |

## Steps

1. **Fix the order of the drill.** Total, segment, sub-segment, region and customer gives everyone the same map.
2. **Match names across the sources.** A drill breaks when a customer changes spelling.
3. **Prepare small datasets for each level.** The page stays fast without recalculating everything.
4. **Test that each level sums to its parent.** This is the main trust check.
5. **Build headline tiles as entry points.** Readers begin with the number they care about.
6. **Write one sentence after each click.** It states the selection, value, share and largest item.
7. **Let the reader copy the trail.** It can go straight into meeting notes.
8. **Add a few saved paths.** They answer common questions in one click.

```mermaid
flowchart TD
  A[Source tables] --> B[Match customer IDs]
  B --> C[Datasets by level]
  C --> D{Children equal parent?}
  D -->|No| E[Show unexplained amount]
  D -->|Yes| F[Headline tile]
  E --> F
  F --> G[Segment]
  G --> H[Region]
  H --> I[Customer]
  G --> J[Written trail]
  H --> J
  I --> J
```

## The rules inside it

- **Parent check.** Child totals plus any unexplained amount equal the parent.
- **Share.** Selected value divided by its immediate parent. The base is always named.
- **Weighted pipeline.** Value multiplied by the stage probability. It is never added to contracted value without a label.
- **Trail text.** Templates fill in calculated values. AI does not generate the numbers.
- **Sort order.** Largest absolute effect first, so large negatives are not buried.
- **Edge cases.** Zero parent, negative margin, one-child levels, unknown region and customers in more than one segment.

## What you end up with

| Area | Contents |
| --- | --- |
| Header | Period, unit and data status |
| Tiles | Headline measures |
| Drill panel | Current level with bars and values |
| Breadcrumb | Path with one-click return |
| Trail | One sentence per step with copy button |
| Context | Trend and comparison for the selected item |
| Data notes | Known gaps and definitions |

## Choices, and what they cost

- **Fixed drill order.** It reduces freedom and makes answers comparable. Filters cover other questions.
- **Unexplained amount is visible.** It looks less tidy and is more honest.
- **Template sentences.** They are plain and repeatable. Free AI commentary would sound better and be harder to check.
- **Prepared data.** Fast to open but only as current as the last refresh.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| customers | customer\_id, name, region | text | 90 customers, 7 regions |
| performance | customer\_id, segment, sub\_segment, month, revenue, direct\_cost | mixed | 100 to 7,000 credits |
| contracts | contract\_id, customer\_id, month, value | mixed | 200 rows |
| pipeline | deal\_id, customer\_id, stage, value, expected\_month | mixed | 70 rows |
| notes | customer\_id, month, note | text | 30 rows |

**Mistakes to plant, so you can see whether the checks work:** duplicate customer records, one segment that does not sum, an unknown region, a negative margin, a deal with no stage and a contract with an unmatched name.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Create a single-file interactive HTML dashboard with click-to-drill navigation and a written trail. Generate all data and show SYNTHETIC DATA in the header.

DATA (fixed seed, 12 invented months)
- customers: customer_id, name (Client 001 style), region. 90 rows, 7 regions.
- performance: customer_id, segment, sub_segment, month, revenue, direct_cost. Values from 100 to 7,000 credits.
- contracts: contract_id, customer_id, month, value.
- pipeline: deal_id, customer_id, stage, value, expected_month. Use invented stage probabilities.
- notes: customer_id, month, note.
Plant: duplicate customers, one parent total with an unexplained difference, unknown region, negative margin, missing stage, unmatched contract name.

BEHAVIOUR
1. Headline tiles: revenue, margin, contracted value, weighted pipeline.
2. Click path: total, segment, sub-segment, region, customer.
3. At every level show value, share of parent, trend and items sorted by absolute size.
4. Show UNEXPLAINED when children do not equal the parent. Never hide or spread it.
5. Add one template sentence to the trail after each click. State the measure, item, value, share and base.
6. Breadcrumb, reset, copy trail and three saved paths.
7. Toggle between revenue and margin.
8. Data notes panel with definitions and planted issues found.

BUILD
A Python preparation script writes one JSON file per level and a check report. The page uses plain JavaScript or a common charting library. It must work on mobile and with a keyboard.

TESTS
- Each parent equals children plus UNEXPLAINED.
- Trail values equal displayed values.
- Merged duplicates do not change total revenue.
- Saved paths open the correct level.
Include README, data dictionary and screenshots.
```

[All guides](../README.md#guides)
