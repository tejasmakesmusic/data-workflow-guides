# Find the month hidden in an invoice

Work out which month an invoice is for, say how sure you are, and send the unclear ones to a person.

## Start small

Take last month's invoices and add one column by hand: which month was the work done? Note what told you. Those notes are your first rules.

## The problem

Service businesses often invoice after the work is done. The invoice date says when the bill was raised, not when the service was delivered. Most accounting exports have no service period field, so someone reads each description and types the month in by hand.

Every later step depends on that month: matching bills to delivery, accruals, deferrals and ageing. A wrong month creates two errors, one in each period.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Invoice export from an ERP | Date, amount, free-text description, project code | No service period, codes missing or typed differently |
| Delivery log | Project, delivery month, delivered amount | Late entries, small rounding gaps |
| Project master | Valid codes and names | Old codes still in use, aliases |

## Steps

1. **Standardise codes, dates and amounts.** Matching on raw text fails for reasons that have nothing to do with the logic.
2. **Look for a month in the description.** It is the most direct evidence when it exists.
3. **Match on project and amount against the delivery log.** This covers invoices whose text says nothing useful.
4. **Fall back to the usual billing lag.** It is an assumption, so it always carries a low confidence label.
5. **Send ties, conflicts and blanks to a review queue.** A visible question is cheaper than a silent guess.
6. **Test each tier on invoices a person has already labelled.** Coverage alone says nothing about accuracy.
7. **Save reviewer decisions.** They become the test set for the next change.

```mermaid
flowchart TD
  A[Invoice export] --> B[Clean codes and dates]
  B --> C{Month in text?}
  C -->|Yes| H[High confidence]
  C -->|No| D{One delivery match?}
  D -->|Yes| H
  D -->|Several| R[Review queue]
  D -->|None| E{Usual lag known?}
  E -->|Yes| L[Low confidence]
  E -->|No| R
  L --> R
  H --> O[Labelled invoices]
  R --> O
  O --> T[Accuracy test by tier]
```

## The rules inside it

- **Text tier.** Recognise full and short month names, numeric months and date ranges. A month with no year takes the closest sensible year to the invoice date.
- **Ranges.** Pick one written convention, such as the final month or an even split, and apply it everywhere.
- **Amount tier.** Compare within a small configurable tolerance. Accept only when exactly one delivery month fits.
- **Conflict check.** If the text and the amount point to different months, neither wins. The row goes to review.
- **Credit notes.** They inherit the period of the invoice they reverse.
- **Lag tier.** Use the most common lag for that project and only when there is enough history.
- **Edge cases.** Advance billing, milestone billing with no month, one invoice covering several projects and duplicate invoice numbers.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Share of rows by tier and the accuracy of each tier |
| Labelled invoices | Original row plus service period, tier, confidence and reason |
| Review queue | Unresolved rows with the candidate months side by side |
| Accuracy test | Predicted against known period with every miss listed |
| Settings | Tolerance, range convention and minimum history |

## Choices, and what they cost

- **Rules before AI.** Rules can be explained row by row. The cost is that unusual wording needs new patterns.
- **Tiers instead of one blended score.** A reviewer can see why a row matched. A blended score might resolve a few more rows but would be harder to challenge.
- **Strict uniqueness.** This lowers automatic coverage and keeps false matches out.
- **The lag tier is labelled as a guess.** It is useful for estimates and unsafe for final entries.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| invoices | invoice\_id | text | INV-0001 upwards |
| invoices | project\_id | text | P-001 to P-040 |
| invoices | invoice\_date | date | One made-up year |
| invoices | description | text | From a template list |
| invoices | amount | decimal | 100 to 9,000 credits |
| deliveries | project\_id | text | P-001 to P-040 |
| deliveries | delivery\_month | month | Same year |
| deliveries | amount | decimal | 100 to 9,000 credits |
| truth | invoice\_id, service\_month | text, month | Hidden answer key |

**Mistakes to plant, so you can see whether the checks work:** descriptions with no month, a month with no year, a date range, codes with stray spaces, two months with the same amount, text that contradicts the amount, credit notes and advance invoices.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a small Python project that works out the service month of invoices from messy data. Use only synthetic data that you generate. Label every file SYNTHETIC.

DATA (fixed random seed)
- invoices: invoice_id, project_id, invoice_date, description, amount. 600 rows, 40 projects, one invented year, amounts 100 to 9,000 credits.
- deliveries: project_id, delivery_month, amount. One row per active project and month.
- truth: invoice_id, service_month. Use only for scoring, never for matching.
Base each invoice on a delivery. Mix same-month, one-month-late, later and advance billing.
Plant these errors: no month in text, month without year, date ranges, stray spaces and case differences in codes, two months with equal amounts, text that conflicts with the amount, credit notes, duplicate invoice numbers.

LOGIC, in this order
1. Clean codes, dates and amounts. Keep the originals.
2. Text tier: find a month or range in the description. For ranges apply one convention chosen in config: first month, final month or even split.
3. Amount tier: match project and amount within a configurable tolerance. Accept only one unique month.
4. If text and amount disagree, send to review.
5. Lag tier: use the project's most common lag if it has at least 5 resolved invoices. Mark LOW confidence.
6. Credit notes inherit the period of the original invoice.
7. Everything else goes to review with its candidate months.

OUTPUT
An Excel workbook with tabs Summary, Labelled invoices, Review queue, Accuracy test and Settings. Every row shows tier, confidence and a plain-language reason.

TESTS
- Row count in equals labelled plus review.
- No invoice appears twice in the results unless it was a planted duplicate, which must be flagged.
- Accuracy is reported per tier, not only overall.
- The truth table is never read by the matching code.
Add a README covering method, limits and how to change the settings.
```

[All guides](../README.md#guides)
