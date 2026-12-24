# Rebuild a messy ledger

Decide what one row means, give everything an ID and log every change.

## Start small

Finish this sentence for your main sheet: "One row is one…". If you need the word "or", that is the first thing to fix.

## The problem

A contract ledger that grows over several years tends to collect different habits. One row is a whole contract, the next is a single month and a third is a correction. Names are typed in several ways and IDs change between systems.

The totals may still look right. Counts, renewals, averages and customer history do not, because each depends on what a row represents.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Existing ledger | Contracts, values and dates | Mixed row levels, blanks, merged concepts |
| CRM | Customer and deal records | Duplicate customers, old names |
| ERP | Delivered and invoiced amounts | Different project IDs |
| Contract files | Value, term and renewal | Missing or superseded versions |

## Steps

1. **Freeze the original.** Every change needs something to compare with.
2. **Profile before editing.** Counting blanks, duplicates and row types shows the size of each problem.
3. **Write the row definition for each contract type.** Some types need monthly rows and others need one row per contract.
4. **Add a master contract ID above the row.** Detail stays available while renewals and extensions roll up correctly.
5. **Resolve customer names to one ID.** Keep every alias so future files match.
6. **Build a crosswalk between system IDs.** No system has to change its own codes.
7. **Apply fixes by script with a reason for each.** Manual edits cannot be repeated or reviewed.
8. **Compare old and new totals after each step.** Any movement must be explained immediately.

```mermaid
flowchart TD
  A[Frozen original] --> B[Profile issues]
  B --> C[Define row level]
  C --> D[Resolve customer IDs]
  D --> E[Master contract IDs]
  E --> F[System ID crosswalk]
  F --> G[Scripted fixes]
  G --> H{Totals explained?}
  H -->|No| B
  H -->|Yes| I[Clean ledger]
  G --> J[Change log]
```

## The rules inside it

- **Row level.** Defined by contract type and written in the workbook. No tab mixes two levels.
- **New or existing.** The first contract for a customer is new. Renewals and extensions stay under the same master.
- **Name matching.** Clean the text, remove legal suffixes, match on known aliases, then use fuzzy matching only to suggest candidates.
- **Corrections.** An adjustment points to the row it corrects. It is not counted as a new contract.
- **Remaining value.** Contract value less delivered value, shown only while the contract is open.
- **Contract value is never edited to fit delivery.** A difference is a finding.
- **Edge cases.** Zero-value contracts, cancellations, overlapping renewals, customer mergers and credit notes.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Counts and values with checks |
| Contracts | One row at the stated level |
| Master contracts | Roll-up with first start and latest end |
| Monthly delivery | Delivered amounts linked to a contract |
| Customer master | One ID per customer with aliases |
| ID crosswalk | Matching IDs across systems |
| Change log | Old value, new value, reason and date |
| Open issues | Rows that need a decision |

## Choices, and what they cost

- **Two levels instead of one.** Users must know which to count, but neither detail nor history is lost.
- **Fuzzy matching only suggests.** It takes more review and prevents two customers becoming one.
- **Crosswalk instead of recoding.** Source systems stay stable. The crosswalk needs an owner.
- **Excel stays the working format.** People can keep using it. The limits are concurrency and file size.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| ledger\_raw | row\_id, customer\_name, contract\_ref, contract\_type, start, finish, value | mixed | 700 rows, 300 to 40,000 credits |
| crm | customer\_id, customer\_name, status | text | 130 rows for 110 true customers |
| delivery | project\_ref, month, amount | mixed | 2,000 rows |
| truth | row\_id, true\_customer\_id, true\_master\_id | text | Hidden answer key |

**Mistakes to plant, so you can see whether the checks work:** mixed row levels, spelling variants, a renamed customer, two similar but separate customers, orphan delivery rows, corrections entered as contracts, missing end dates and duplicate references.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Create a data-cleaning project that rebuilds a messy contract ledger. Generate all data and label it SYNTHETIC. Use names such as Client 001 with invented spelling variants.

DATA (fixed seed)
- ledger_raw: row_id, customer_name, contract_ref, contract_type (FIXED, MONTHLY, SUBSCRIPTION), start, finish, value, note. 700 rows, values 300 to 40,000 credits.
- crm: customer_id, customer_name, status. 130 rows describing 110 true customers.
- delivery: project_ref, month, amount. 2,000 rows.
- truth: row_id, true_customer_id, true_master_id. For scoring only.
Plant: contract rows mixed with monthly rows, aliases, a renamed customer, two similar customers that must stay separate, orphan delivery rows, corrections entered as new contracts, missing end dates, duplicate references, credit rows.

STEPS
1. Freeze and hash the raw file.
2. Produce a profile report.
3. Apply a documented row level for each contract type.
4. Match customers: exact, cleaned, known alias, then fuzzy suggestions for human review. Never merge on a fuzzy score alone.
5. Create master_contract_id for renewals, extensions and monthly rows of the same agreement.
6. Build a crosswalk between contract_ref and project_ref.
7. Link corrections to the row they correct.
8. Write every change to a log with old value, new value, rule and timestamp.
9. After each step compare row count, contract count and total value with the previous step and explain movement.

OUTPUT
Excel workbook: Summary, Contracts, Master contracts, Monthly delivery, Customer master, ID crosswalk, Change log, Open issues. Also export CSV files.

TESTS
- No tab mixes row levels.
- Every delivery row links to a contract or appears in Open issues.
- The two similar customers remain separate.
- Total movement equals the sum of logged changes.
- A second run produces the same output.
Include a README and match quality scores against truth.
```

[All guides](../README.md#guides)
