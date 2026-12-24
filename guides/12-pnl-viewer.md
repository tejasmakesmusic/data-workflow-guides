# Put a reading view on a crowded P&L

Make a big sheet easy to read without making a second copy of the numbers.

## Start small

Ask three readers which five lines they look for. Make one tab that shows only those, linked to the original cells.

## The problem

A P&L spreadsheet serves two groups badly at the same time. The people who maintain it need every row, formula and helper column. The people who read it want one segment, one period and an explanation.

Moving the data into a separate dashboard creates another place for numbers to go wrong. The aim is a better reading layer without a second version of the truth.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| P&L tab | Lines by month and segment | Blank spacer rows, repeated labels |
| Transaction tabs | Customer and project detail | Aliases, missing IDs |
| Quarterly tab | Control totals | Different row order |
| Settings | Line types and labels | New lines not yet classified |

## Steps

1. **List the questions readers ask.** The interface should follow questions, not sheet layout.
2. **Read the sheet by labels, not fixed rows.** Someone will insert a row.
3. **Classify each line.** Flows, balances and ratios roll up in different ways.
4. **Calculate quarters and half-years.** Compare them with the existing quarterly tab.
5. **Connect a P&L line to its detail.** A reader can move from a total to the customers behind it.
6. **Add search, filters and collapsible groups.** Detail is present but out of the way.
7. **Link each number back to its row.** Anyone can check the source in one click.
8. **Show errors openly.** If a label is missing, the page says so instead of showing zero.

```mermaid
flowchart TD
  A[P&L tab] --> C[Read by label]
  B[Detail tabs] --> C
  C --> D[Period roll-ups]
  D --> E{Matches control tab?}
  E -->|No| F[Visible warning]
  E -->|Yes| G[Read-only viewer]
  G --> H[Search and filter]
  G --> I[Drill to detail]
  I --> J[Link to source row]
```

## The rules inside it

- **Flows** such as revenue and cost are summed across months.
- **Balances** such as cash and headcount use the last month of the period.
- **Ratios** are recalculated from period totals. They are never summed or averaged.
- **Change** is shown against the previous comparable period. A change from zero shows as “new”, not as a percentage.
- **Drill check.** Detail total is compared with the P&L line, and any difference is displayed.
- **Edge cases.** Open months, restated months, negative values, renamed lines and customers with several names.

## What you end up with

| Page | Layout |
| --- | --- |
| Summary | Key measures, short list of movements and trend charts |
| P&L | Period columns, segment selector, collapsible groups and search |
| Customers and projects | Filterable table with drill-down |
| Detail drawer | Trend, period values and link to source row |

Readers can export the current view as CSV.

## Choices, and what they cost

- **No stored copy.** The page always reflects the sheet. Loading is slower than a database-backed app.
- **Few calculations in the viewer.** It limits features and keeps logic easy to check.
- **Label lookup.** It survives inserted rows but breaks if a label changes, so the app validates labels at start-up.
- **Same access as the sheet.** Permissions are simple. Row-level access would need a different design.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| pnl | segment, line, line\_type, month\_1 to month\_12 | text and decimals | 3 segments, 18 lines |
| detail | row\_id, customer\_id, project\_id, segment, line, month, amount | mixed | 900 rows, 50 to 5,000 credits |
| quarterly | segment, line, quarter, amount | mixed | Control totals |
| aliases | alias, customer\_id | text | 20 rows |

**Mistakes to plant, so you can see whether the checks work:** an inserted blank row, a renamed line, one detail row missing, a ratio stored as text, two aliases for one customer and an open month with partial data.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a read-only P&L viewer as a Google Apps Script web app bound to a Google Sheet. Generate the sheet with synthetic data and show SYNTHETIC DATA in the header.

SHEET DATA
- PnL: segment, line, line_type (FLOW, BALANCE, RATIO), 12 month columns. Three invented segments and 18 lines. Include blank rows between sections.
- Detail: row_id, customer_id, project_id, segment, line, month, amount. 900 rows from 50 to 5,000 credits. It must sum to the FLOW lines except for one planted gap.
- Quarterly: control totals by segment, line and quarter.
- Aliases: alias, customer_id.
Plant: an inserted row, a renamed line, a missing detail row, a ratio stored as text, duplicate aliases, a partial open month.

SERVER CODE
- Locate rows and columns by label. Return a clear error if a required label is missing.
- Sum FLOW lines, take the last month for BALANCE lines and recalculate RATIO lines from totals.
- Compare quarterly results with the control tab and return any differences.
- Provide a detail function with filters. Cache for a short time.
- Never write to the sheet.

INTERFACE
- Tabs: Summary, P&L, Customers and projects.
- Segment and period selectors, search, collapsible groups, number unit switch, CSV export.
- Detail drawer with trend chart, values and a link to the source row.
- Clear states for loading, empty, error and partial month.
- Keyboard access and readable contrast.

TESTS
- Viewer totals equal sheet totals for all periods.
- Inserting a row does not break the app.
- Renaming a line produces a visible warning.
- The missing detail row appears as a difference.
Provide Code.gs, Index.html, sample data generator, setup guide and known limits.
```

[All guides](../README.md#guides)
