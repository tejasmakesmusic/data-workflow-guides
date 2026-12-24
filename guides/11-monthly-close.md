# Run a monthly report that checks itself

Test files as they arrive and don't release the report until the checks pass.

## Start small

Make a list of every file next month's report needs, who sends it and when. Look at it on day one instead of the last day.

## The problem

Monthly management reporting pulls figures from several teams. Each file arrives in its own format and at its own time. If checks happen only at the end, the person preparing the report finds every problem at once, close to the deadline.

A second risk is quiet change. When someone updates a closed month, last month’s report no longer agrees with this month’s version.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Delivery teams | Work delivered in the month | Missing IDs, provisional values |
| Finance | Direct and indirect costs | Reclassified lines, late bills |
| People team | Payroll and headcount totals | Joiners and leavers near month end |
| Bank summary | Closing cash | Different cut-off date |
| Last report | Closed months and formulas | Manual overrides |

## Steps

1. **List expected inputs before month end.** A missing file is visible on day one.
2. **Check each file on arrival.** The sender still remembers the detail.
3. **Map names and codes to the master.** New items are approved before they enter the report.
4. **Load into data tabs only.** Report tabs contain formulas and no typed numbers.
5. **Apply timing adjustments from a separate list.** Judgement stays visible and reversible.
6. **Run the controls.** They cover completeness, totals, formulas and changes to closed months.
7. **Review movements.** A number can pass every check and still make no sense.
8. **Build offline, approve, then update the shared version.** Readers never see a half-finished report.
9. **Send a short summary with open points.** Provisional numbers are labelled.

```mermaid
flowchart TD
  A[Expected input list] --> B[Files received]
  B --> C{Arrival checks}
  C -->|Fail| D[Query to sender]
  D --> B
  C -->|Pass| E[Load data tabs]
  E --> F[Adjustments list]
  F --> G{Controls pass?}
  G -->|No| H[Fix and log]
  H --> E
  G -->|Yes| I[Movement review]
  I --> J[Approval]
  J --> K[Shared report and summary]
```

## The rules inside it

- **Completeness.** Every expected source has a status of received, provisional or missing.
- **Tie-out.** Totals in the report equal totals in each input file.
- **Cross-tab checks.** The summary, segment and entity views agree with one another.
- **Closed-month check.** Compare every earlier month with a saved snapshot. Any movement needs a reason.
- **Formula check.** Look for typed values where formulas should be and for ranges that stop too early.
- **Movement review.** Flag changes above a threshold agreed with the report owner.
- **Edge cases.** Late files, a new segment, a reclassified cost and a correction that belongs to a closed month.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Main measures with current, prior and year to date |
| Segment view | The same lines for each segment |
| Data tabs | One per source at line level |
| Adjustments | Amount, reason, approver and reversal month |
| Controls | Every check with pass or fail |
| Change log | Updates after first release |

The covering note has highlights, a short table, open points and next steps.

## Choices, and what they cost

- **Early checks.** They create more small messages during the month and fewer surprises at the end.
- **Spreadsheet instead of a BI tool.** Finance teams can inspect formulas. Controls have to be built by hand.
- **Closed months stay closed.** Corrections appear in the open month with a note. This keeps history stable but needs clear labelling.
- **Approval before release.** It adds a step and gives one clear owner for each version.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| activity | line\_id, customer\_id, segment, month, amount, direct\_cost | mixed | 12 months, 100 to 6,000 credits |
| overheads | line\_id, category, segment, month, amount | mixed | 50 to 3,000 credits |
| payroll | department, month, amount, heads | mixed | 8 departments |
| cash | month, closing\_balance | mixed | 20,000 to 60,000 credits |
| adjustments | adjustment\_id, month, amount, reason, reversal\_month | mixed | 15 rows |
| snapshot | month, line, amount | mixed | Closed months |

**Mistakes to plant, so you can see whether the checks work:** a missing file, a changed closed month, a typed number over a formula, a new customer without an ID, a range that misses the last row, a cost in the wrong segment and an adjustment with no reversal.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a monthly management reporting pack for a fictional company with three segments. Generate all data and label it SYNTHETIC.

DATA (fixed seed, 12 invented months, last month open)
- activity: line_id, customer_id, segment, month, amount (100 to 6,000 credits), direct_cost.
- overheads: line_id, category, segment, month, amount (50 to 3,000 credits).
- payroll: department, month, amount, heads.
- cash: month, closing_balance.
- adjustments: adjustment_id, month, segment, line, amount, reason, approver_role, reversal_month.
- snapshot: closed-month values as first released.
Plant: one missing source, one changed closed month, one hard-coded total, one customer without an ID, one formula range that is too short, one cost in the wrong segment, one adjustment without a reversal.

WORKFLOW
1. Input tracker with expected, received, provisional and missing.
2. Arrival checks: columns, dates, duplicates, IDs and file total.
3. Load to data tabs. Report tabs use formulas only.
4. Apply adjustments from the list.
5. Controls: source totals, segment total equals company total, closed months equal snapshot, no typed values in formula cells, complete ranges, adjustment reversals.
6. Movement review with a threshold in Settings.
7. Release flag that turns READY only when all critical controls pass.

OUTPUT
Excel workbook: Summary, Segment view, Activity, Overheads, Payroll, Cash, Adjustments, Input tracker, Controls, Change log, Settings. Also create a one-page draft note with highlights, a small table and open points. The note must take numbers from the workbook.

TESTS
- The dirty version shows READY = NO and lists every planted issue.
- The clean version shows READY = YES.
- Changing one input updates all report tabs.
- No formula errors.
Include a README with a close checklist.
```

[All guides](../README.md#guides)
