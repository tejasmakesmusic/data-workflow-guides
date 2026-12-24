# Keep cash and billing apart

Show when money really moves on each project, next to what was invoiced.

## Start small

For one project, write three dates: invoice sent, customer paid, supplier paid. The gap between the last two is what you're funding.

## The problem

A project can look profitable while using cash. Work is billed today, the customer pays later and the supplier may need payment in between.

Many simple trackers put invoices and receipts in the same column. That mixes a promise to pay with money in the bank. The template needs both, clearly labelled, because each explains a different part of the picture.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Customer invoices | Amount billed and date | Missing project, credit notes |
| Bank receipts | Cash collected | Part payments, unclear reference |
| Supplier bills | Amount owed | Late bills, missing due dates |
| Supplier payments | Cash paid | One payment for several bills |
| Project list | Project and business group | Duplicate names |

## Steps

1. **Define each transaction type as cash or non-cash.** It prevents the main mistake.
2. **Use one transaction table.** Reports can be rebuilt from the same rows.
3. **Look up project details from settings.** Users do not type the group repeatedly.
4. **Summarise by week and month.** Weeks help action and months show trend.
5. **Roll receivables and payables forward.** Closing balances need opening balances.
6. **Calculate days from totals.** Ratios from different projects cannot be added.
7. **Add checks and clear warnings.** A blank project or date should not disappear from the report.
8. **Test with a small example by hand.** It proves the signs and timing.

```mermaid
flowchart TD
  A[Transaction table] --> C{Cash or non-cash}
  B[Project settings] --> A
  C -->|Cash| D[Weekly cash flow]
  C -->|Non-cash| E[Billing and bills]
  D --> F[Receivable and payable balances]
  E --> F
  F --> G[Receivable and payable days]
  D --> H[Monthly summary]
  G --> H
  H --> I[Checks]
```

## The rules inside it

- **Net cash flow.** Receipts less supplier payments and internal cash costs.
- **Receivables.** Opening plus invoices less receipts and credits.
- **Payables.** Opening plus bills less payments and credits.
- **Receivable days.** Closing receivables divided by billing for the period, times days in the period.
- **Payable days.** Closing payables divided by supplier bills, times days in the period.
- **Group totals.** Recalculate days from group balances. Never add or average project days.
- **Edge cases.** No billing in the period, advance receipts, negative balances, five-week months and unmatched payments.

## What you end up with

| Tab | Contents |
| --- | --- |
| Guide | Transaction types, signs and examples |
| Settings | Projects, groups, periods and opening balances |
| Transactions | One row per event |
| Weekly cash | Cash in, cash out and net by project |
| Monthly summary | Cash, billing, balances and days |
| Checks | Missing fields, totals and unmatched rows |

## Choices, and what they cost

- **One table with types.** It is easier to total than separate lists. Users must choose the right type, so dropdowns are essential.
- **Closing-balance days.** The formula is simple and can jump at month end. Average balances are smoother.
- **Excel formulas.** Anyone can inspect them. Bank links and automatic matching are outside the template.
- **Blank instead of zero for undefined days.** Zero days would suggest instant payment.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional event design studio.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| projects | project\_id, name, group | text | 12 projects, 3 groups |
| transactions | transaction\_id, project\_id, date, type, amount, reference | mixed | 500 rows, 20 to 4,000 credits |
| openings | project\_id, receivable, payable | mixed | 0 to 6,000 credits |
| periods | week\_start, month, days | mixed | 6 invented months |

**Mistakes to plant, so you can see whether the checks work:** an invoice marked as cash, a blank project, a duplicate receipt, an advance payment, a payment covering two bills, a zero-billing month and a date outside the report.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build an Excel project cash flow template for a fictional event design studio. Fill it with synthetic data and label it SYNTHETIC. Also provide an empty version.

DATA (fixed seed)
- projects: project_id, name, group. 12 projects and 3 groups.
- transactions: transaction_id, project_id, date, type, amount from 20 to 4,000 credits, reference. 500 rows over 6 invented months.
- openings: project_id, receivable, payable.
Types: INVOICE, CUSTOMER RECEIPT, SUPPLIER BILL, SUPPLIER PAYMENT, INTERNAL CASH COST, CUSTOMER CREDIT, SUPPLIER CREDIT.
Plant: invoice treated as cash, blank project, duplicate receipt, advance payment, one payment for two bills, zero-billing month and date outside range.

BUILD
- Tabs: Guide, Settings, Transactions, Weekly cash, Monthly summary, Checks.
- Use dropdowns for project and type. Look up group from Settings.
- Users enter positive amounts. The type controls the sign.
- Weekly cash contains only cash types.
- Monthly summary shows billing, receipts, bills, payments, net cash, closing receivable, closing payable, receivable days and payable days.
- Calculate group and total days from group and total values.
- Undefined days show as blank with a note.
- Use conditional formats sparingly and add a simple cash trend chart.

TESTS
- Closing balance = opening + additions - reductions for every project.
- Weekly cash totals equal monthly cash totals after allowing for month boundaries.
- Changing an invoice does not change cash.
- Total days are not a sum or average.
- All planted issues appear in Checks.
- No formula errors in the empty version.
Include a one-page guide and a three-transaction example worked by hand.
```

[All guides](../README.md#guides)
