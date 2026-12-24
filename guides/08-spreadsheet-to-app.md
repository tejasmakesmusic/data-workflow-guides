# Turn a contract spreadsheet into an app

Move informal rules into a proper database without losing what they mean.

## Start small

Write down ten rules people "just know" about the sheet. Each one becomes a test before anyone builds a screen.

## The problem

A shared spreadsheet works well until several people edit it, history matters and other systems need to connect. At that point it is doing the job of a database without keys, roles or a proper change history.

The hard part is not drawing screens. It is moving years of informal rules into a structure without losing the meaning people rely on.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Contract workbook | Contracts and history | Mixed row levels, manual codes |
| ERP exports | Invoices and supplier bills | Different IDs and formats |
| CRM | Customer attributes | Incomplete or outdated fields |
| Rules registry | Definitions and statuses | Exceptions without examples |

## Steps

1. **Clean the source before designing screens.** An app with bad data loses trust on the first day.
2. **Model the business objects.** Customer, master contract, order, delivery line, invoice and payment each have one table.
3. **Write rules as tests.** Users and developers can agree on examples.
4. **Build the load pipeline early.** It will run many times.
5. **Load locally and compare totals.** Nothing reaches the live database until the dry run passes.
6. **Design pages around tasks.** Finding a contract differs from explaining a balance.
7. **Add roles and an audit trail.** People should see and change only what they need.
8. **Release first as a checking tool.** The spreadsheet remains the master until the app has earned trust.
9. **Plan backup and restore.** A backup counts only after a test restore.

```mermaid
flowchart TD
  A[Clean workbook] --> D[Load pipeline]
  B[ERP exports] --> D
  C[CRM data] --> D
  D --> E[Local database]
  E --> F{Totals and rules pass?}
  F -->|No| G[Fix source or rule]
  G --> D
  F -->|Yes| H[Staging]
  H --> I[Approval]
  I --> J[Live database]
  J --> K[Web app by role]
```

## The rules inside it

- **Parent and child records.** A master contract has many orders. An order has many delivery and invoice lines.
- **Two dates.** Service month and reported month are stored separately. Both questions can be answered.
- **Balances are calculated.** Users do not type unbilled, deferred or remaining amounts.
- **Status rules.** A contract closes from its dates and delivery state, with a recorded override if needed.
- **Repeatable loads.** The same file loaded twice produces the same database.
- **Audit trail.** Old value, new value, user, time and reason.
- **Edge cases.** Corrections to closed periods, merged customers, partial loads, conflicting edits and a failed migration.

## What you end up with

| Area | Contents |
| --- | --- |
| Contract list | Search, filters and status |
| Contract page | Terms, orders, delivery, invoices and balances |
| Reconciliation | Balance at a chosen date with its calculation |
| Data checks | Failed rules and missing links |
| Imports | File, dry-run result, approval and history |
| Admin | Roles, reference data and audit trail |

## Choices, and what they cost

- **Postgres.** Constraints protect the data. It takes more upfront thinking than a flexible document store.
- **Full reload before launch.** It is simpler than fixing records one at a time. After launch, changes must be incremental.
- **Familiar layouts.** Users recognise the tables. The app may feel less modern at first.
- **Checking tool first.** Adoption is slower and the risk is lower.
- **Refresh on demand.** Pages reload when a user opens or saves something. A view can be slightly out of date.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| customers | customer\_id, name, region | text | 70 rows |
| master\_contracts | master\_id, customer\_id, start\_date, end\_date | mixed | 100 rows |
| orders | order\_id, master\_id, type, value, status | mixed | 180 rows, 400 to 30,000 credits |
| deliveries | line\_id, order\_id, service\_month, reported\_month, amount | mixed | 1,200 rows |
| invoices | invoice\_id, order\_id, service\_month, amount | mixed | 1,000 rows |
| users | user\_id, role | text | 5 demo users |

**Mistakes to plant, so you can see whether the checks work:** duplicate import, orphan order, invoice without an order, an invalid status, a change to a closed month and two users editing the same record.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a demo contract and revenue tracking web app. All data must be synthetic. Show DEMO DATA on every page.

STACK
Next.js with TypeScript, Postgres in Docker, SQL migrations, server-side validation and automated tests. Use environment variables with an example file.

DATA MODEL
- customers, master_contracts, orders, deliveries, invoices, imports, users, audit_log.
- master_contracts has many orders. orders has many deliveries and invoices.
- deliveries stores service_month and reported_month separately.
- Use foreign keys, unique constraints, created_at and updated_at.
Generate 70 customers, 100 master contracts, 180 orders worth 400 to 30,000 credits, 1,200 deliveries and 1,000 invoices for invented periods.

FEATURES
1. Contract list with search, filters and pagination.
2. Contract page with terms, orders, deliveries, invoices and calculated balances.
3. Reconciliation at a selected date. Show the formula and records behind each balance.
4. CSV import with dry run, error report, approval and rollback.
5. Data checks page.
6. Roles: viewer, editor, approver, admin. Enforce them on the server.
7. Audit log for each change.
8. Data refresh on demand.

LOGIC
Unbilled is delivered above billed. Deferred is billed above delivered. Remaining is order value less delivered while open. Never net different balance types. Use decimal types for money.

TESTS
- Importing the same file twice makes no duplicates.
- A viewer cannot edit through the API.
- Calculated balances match test cases.
- A failed import changes nothing.
- Backup and restore are tested.
Plant duplicate imports, orphans, invalid status, closed-month edits and conflicting edits.
Provide README, entity diagram, seed script, test report and a short product tour.
```

[All guides](../README.md#guides)
