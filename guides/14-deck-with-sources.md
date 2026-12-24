# Give every number on a slide a source

Link each figure to a workbook cell so a correction reaches every slide.

## Start small

Before your next review, list every number in the deck with the cell it came from. The ones you can't place are the ones to check.

## The problem

Review decks change until the meeting starts. A number is corrected in the workbook, copied to one slide and forgotten on two others. The deck then argues with itself.

There is a content problem as well. Many review decks repeat a report page by page. Readers leave knowing what happened but not what needs a decision.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Reporting workbook | Performance figures | Different units and rounding |
| Contract and pipeline data | Outlook and risks | Old status, duplicate deals |
| Team notes | Reasons and actions | Opinion mixed with fact |
| Presentation template | Layout and style | Tables too dense for a slide |

## Steps

1. **Write the decision for the meeting.** It decides what belongs in the main deck.
2. **Draft slide headlines before charts.** The story can be tested without design work.
3. **Create a number register.** Each figure has an ID, source cell, unit and rounding rule.
4. **Build slides from the register.** A correction then happens in one place.
5. **Move supporting detail to an appendix.** The main story stays short.
6. **Check slides against the workbook.** Compare every number after each revision.
7. **Check slides against one another.** The same measure must match everywhere.
8. **Render and look at each page.** Automated checks do not see clipped labels or confusing charts.
9. **End with owners and actions.** A review should change what happens next.

```mermaid
flowchart TD
  A[Meeting decision] --> B[Slide headlines]
  C[Workbook] --> D[Number register]
  B --> E[Draft deck]
  D --> E
  E --> F{Numbers match?}
  F -->|No| D
  F -->|Yes| G[Visual review]
  G --> H{Clear and readable?}
  H -->|No| E
  H -->|Yes| I[Approved deck]
```

## The rules inside it

- **Register fields.** Number ID, meaning, period, unit, source, raw value, displayed value and slide.
- **Rounding.** Round once from the source value. If parts do not add up, use a rounding note.
- **Comparisons.** Name the base period and use equal lengths of time.
- **Status label.** Final, provisional or estimate.
- **Text check.** Search headlines and notes for old numbers as well as charts.
- **Edge cases.** Changed units, a revised source, a number inside an image, missing comparisons and a chart with a shortened axis.

## What you end up with

| Slide | Contents |
| --- | --- |
| 1 | Decision needed and short answer |
| 2 | Performance against the comparison period |
| 3 | Main reasons for change |
| 4 | Segment view |
| 5 | Outlook with status labels |
| 6 | Risks and assumptions |
| 7 | Options and recommendation |
| 8 | Actions, owners and dates |
| Appendix | Definitions, detail tables and number register |

## Choices, and what they cost

- **Headlines state a finding.** They require more thought than topic labels and make the deck readable alone.
- **Tables where exact values matter.** Charts are better for shape. Use the form that answers the question.
- **A number register.** It adds setup and saves time when figures change.
- **Short main deck.** Detail is available without controlling the meeting.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional coffee equipment seller.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| performance | month, segment, revenue, direct\_cost, orders | mixed | 6 segments, 12 months, 1,000 to 40,000 credits |
| outlook | month, segment, contracted, possible | mixed | 6 months |
| risks | risk\_id, description, effect, owner\_role | mixed | 12 rows |
| actions | action\_id, action, owner\_role, due\_date, status | mixed | 15 rows |
| number\_register | number\_id, meaning, source\_cell, raw\_value, display\_value, slide | mixed | Created by the build |

**Mistakes to plant, so you can see whether the checks work:** one old number in a headline, two units for one measure, parts that do not sum after rounding, a changed source value, an unlabelled estimate and a label outside its box.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Create a business review presentation for a fictional coffee equipment seller. Generate all data and label the workbook and deck SYNTHETIC. Do not use any real brand or logo.

DATA
- performance: month, segment, revenue, direct_cost, orders. Six segments, 12 invented months, values from 1,000 to 40,000 credits.
- outlook: month, segment, contracted, possible.
- risks: risk_id, description, effect, owner_role.
- actions: action_id, action, owner_role, due_date, status.
Meeting decision: whether to expand one segment or improve delivery times first. Create evidence that makes the choice interesting but supportable.

DELIVERABLES
1. Excel workbook with source data, calculations and Number register.
2. Editable PowerPoint with 8 main slides and an appendix.
3. Python validation script.

SLIDES
Decision and answer, performance, reasons for change, segment view, outlook, risks, options with recommendation, actions. Headlines must be full findings. Use native charts and tables. Add speaker notes with source references.

NUMBER REGISTER
number_id, meaning, period, unit, source_sheet, source_cell, raw_value, rounding, display_value, slide_number, status. Build slide values from this register.

FAULT VERSION
Plant an outdated headline number, mixed units, one changed source value, one estimate without a label, a rounding issue and an overflowing label.

TESTS
- Every number on a slide exists in the register or an allowed list.
- The same number_id has the same display value everywhere.
- The fault version identifies all planted number errors.
- Render each slide to an image and inspect for overlap, clipping and contrast.
Provide the final deck, workbook, validation report and README.
```

[All guides](../README.md#guides)
