# Follow work from delivered to billed to paid

Match three sets of records and give every gap a reason.

## Start small

List every project once, with three columns: delivered, billed, paid. Write one word beside each gap to say why it exists.

## The problem

Delivery, billing and collection happen at different times and are often recorded in different systems. A simple total comparison shows that they differ but not why.

Some gaps are normal, such as work delivered this month and billed next month. Others are missing invoices, duplicate entries or payments matched to the wrong project. The job is to separate the two at a level where someone can act.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Delivery log | Value delivered by project and month | Late or revised entries |
| ERP invoices | Billed amount and invoice date | Missing project code, credit notes |
| Collections tracker | Cash received and date | Part payments, amounts net of tax |
| Opening balances | Unfinished items from last year | Totals with no line detail |

## Steps

1. **Agree the matching level.** Project and service month is detailed enough to explain a gap and stable enough to repeat.
2. **Bring in opening balances by line.** Old invoices otherwise look like new errors.
3. **Put every amount on the same tax and currency basis.** Mixed bases create false differences.
4. **Match delivery to billing.** This gives unbilled and deferred positions.
5. **Match billing to cash.** This gives receivables and their age.
6. **Repeat for supplier costs.** Revenue without its matching cost gives a misleading margin.
7. **Classify every gap.** Timing, missing record, wrong mapping or real difference.
8. **Tie totals back to each source.** A line-level match is only useful if nothing was dropped.

```mermaid
flowchart TD
  A[Delivery log] --> D[Match by project and month]
  B[Invoices] --> D
  O[Opening balances] --> D
  D --> E[Unbilled]
  D --> F[Deferred]
  B --> G[Match invoice to cash]
  C[Collections] --> G
  G --> H[Receivables ageing]
  E --> I[Exceptions by reason]
  F --> I
  H --> I
  I --> J[Tie-out to sources]
```

## The rules inside it

- **Unbilled.** Delivered more than billed, for the same project and service month.
- **Deferred.** Billed more than delivered.
- **Never net the two.** One project can be unbilled while another is deferred, and the net would hide both.
- **Cost side.** Supplier cost expected but not billed is a provision. Cost billed early is a prepayment or deferred cost.
- **Roll-forward.** Opening plus additions less releases equals closing, for each balance.
- **Ageing.** Counted from the invoice due date to a stated reporting date.
- **Edge cases.** Credit notes, part payments, tax withheld by the customer, exchange differences and invoices covering several months.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Delivered, billed, collected and open balances with tie-outs |
| Project view | One row per project and month across all stages |
| Unbilled | Open lines with reason |
| Deferred | Open lines with invoice reference |
| Supplier side | The same treatment for costs |
| Receivables | Open invoices by age |
| Exceptions | Gaps by reason with suggested next step |

Each tab states its unit, period and basis.

## Choices, and what they cost

- **Separate balances.** There are more columns and fewer hidden problems.
- **Simple formulas over clever ones.** A reviewer can trace each number to its source. The workbook is longer as a result.
- **Invoice-level evidence.** It takes more preparation than project totals and lets old items be followed until they close.
- **Reason codes.** They force a decision on each gap. Too many codes would slow people down, so keep the list short.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| deliveries | project\_id, service\_month, amount | text, month, decimal | 45 projects, 200 to 7,000 credits |
| invoices | invoice\_id, project\_id, service\_month, invoice\_date, due\_date, amount, tax | mixed | Tax at an invented flat rate |
| receipts | receipt\_id, invoice\_id, receipt\_date, amount | mixed | Full and part payments |
| supplier\_bills | bill\_id, project\_id, service\_month, amount | mixed | 100 to 5,000 credits |
| expected\_costs | project\_id, service\_month, amount | mixed | 100 to 5,000 credits |
| opening | reference, project\_id, balance\_type, amount | mixed | 30 lines |

**Mistakes to plant, so you can see whether the checks work:** a missing invoice, a duplicate invoice, a receipt on the wrong invoice, a tax-inclusive amount in a tax-exclusive column, a credit note without a reference, an opening item billed again and a cost with no revenue.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a reconciliation of delivered, billed and collected amounts for a fictional project-based services business. Generate all data yourself and label it SYNTHETIC. This demonstrates method and is not accounting advice.

DATA (fixed seed, one invented financial year)
- deliveries: project_id, service_month, amount. 45 projects, 200 to 7,000 credits.
- invoices: invoice_id, project_id, service_month, invoice_date, due_date, amount_ex_tax, tax, original_invoice_id for credit notes.
- receipts: receipt_id, invoice_id, receipt_date, amount.
- expected_costs and supplier_bills: project_id, service_month, amount, bill_id where relevant.
- opening: reference, project_id, balance_type (UNBILLED, DEFERRED, PROVISION, PREPAID COST, RECEIVABLE), amount.
Plant: missing invoice, duplicate invoice, receipt on wrong invoice, tax included by mistake, credit note without reference, opening item billed again, cost without revenue, part payment, tax withheld by the customer.

LOGIC
1. Match delivery to billing by project_id and service_month, after opening items.
2. Delivered above billed is UNBILLED. Billed above delivered is DEFERRED. Never net them across projects.
3. Apply the same logic to costs for PROVISION and PREPAID COST.
4. Match receipts to invoices. Age open invoices from due date to a reporting date set in Settings.
5. Produce a roll-forward for each balance: opening, additions, releases, closing.
6. Give every gap one reason: TIMING, MISSING RECORD, WRONG MAPPING, TAX BASIS, DUPLICATE, REVIEW.

OUTPUT
Excel workbook with Summary, Project view, Unbilled, Deferred, Supplier side, Receivables, Exceptions, Settings and source tabs. Use simple traceable formulas. State unit, period and basis on each tab.

TESTS
- Totals per source equal totals used plus totals listed as excluded.
- Each roll-forward closes to the line detail.
- Every planted error appears in Exceptions with the right reason.
- No formula errors.
Include a README and a one-page explanation with a worked example.
```

[All guides](../README.md#guides)
