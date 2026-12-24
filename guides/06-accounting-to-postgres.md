# Copy accounting data and prove it arrived

Move records into a database, then check every month against the source.

## Start small

After your next export, compare the number of rows and the total for each month with the source. It takes two minutes and finds most gaps.

## The problem

Some accounting systems are built for data entry, not analysis. People export files by hand, and each file is out of date the moment it is saved.

Automating the export solves only half of it. A sync can finish without an error and still miss a month, a deleted entry or a back-dated change. For finance data, “the job ran” is not evidence that the data is complete.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Accounting system interface | Accounts, vouchers and voucher lines | Slow responses, limited filters |
| File exports for past periods | History | Different fields from the live feed |
| Source trial balance | Independent control totals | Changes when old entries are edited |
| Entity settings | Currency and period start | Missing or inconsistent values |

## Steps

1. **Map the source structure.** Stable record IDs decide whether updates are possible.
2. **Load raw data to a staging area.** A mapping mistake can be fixed without calling the source again.
3. **Load history first, then changes.** The two paths have different failure modes.
4. **Write with upserts.** A retry must not create duplicates.
5. **Compare each month with the source.** Counts and totals show silent gaps.
6. **Roll account balances forward.** Opening plus movement should equal the source closing balance.
7. **Show a simple status by month.** People need to know whether they can trust the data today.
8. **Fill gaps by exception.** Reloading only the missing months protects a slow source.

```mermaid
flowchart TD
  A[Accounting system] --> B[Read-only extractor]
  B --> C[Raw staging]
  C --> D[Clean tables]
  D --> E[Month count and total check]
  D --> F[Balance roll-forward check]
  A --> G[Source control totals]
  G --> E
  G --> F
  E --> H{Complete?}
  F --> H
  H -->|Yes| I[Ready for reporting]
  H -->|No| J[Reload missing months]
  J --> B
```

## The rules inside it

- **Change detection.** Use the source’s change marker where one exists. Compare IDs regularly because deletions may not appear as changes.
- **Idempotency.** Source ID plus entity is the unique key. Loading the same batch twice changes nothing.
- **Balanced entries.** Debits and credits must net to zero for every voucher.
- **Month check.** Row count and total by month match the source.
- **Roll-forward.** Opening balance plus movement equals closing balance for each account.
- **Status.** Green means every check passed. Amber means a small open difference. Red means missing or unbalanced data.
- **Edge cases.** Back-dated edits, renamed accounts, interrupted syncs and history loaded from files.

## What you end up with

| Stage | What it holds |
| --- | --- |
| Raw | Original records with load time and batch ID |
| Clean | Accounts, vouchers, lines and entities |
| Control | Check results by entity and month |
| Status page | Last sync, coverage and open differences |
| Run log | Start, finish, rows changed and errors |

## Choices, and what they cost

- **Read-only by design.** The tool can never change the books. Corrections still happen in the source.
- **Separate database.** It isolates failures and adds one more thing to maintain.
- **Completeness checks on every run.** Syncs take longer and silent gaps become visible.
- **Reload by month.** It costs more storage than a pure change feed but is easier to repair.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| entities | entity\_id, currency | text | 2 made-up entities |
| accounts | account\_id, name, type, opening\_balance | mixed | 60 accounts |
| vouchers | voucher\_id, entity\_id, date, type, change\_no | mixed | 3,000 rows, one made-up year |
| voucher\_lines | line\_id, voucher\_id, account\_id, amount | mixed | 5 to 6,000 credits, signed |
| source\_controls | entity\_id, month, voucher\_count, total\_debit | mixed | Calculated from the source |

**Mistakes to plant, so you can see whether the checks work:** one month missing from the feed, a deleted voucher, a back-dated edit, a duplicate batch, an unbalanced voucher, a renamed account and a sync that stops halfway.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a demo data pipeline that copies accounting records from a mock source into Postgres and proves completeness. Use only synthetic data. Do not connect to any real accounting system.

MOCK SOURCE
Create a small local HTTP service that serves accounts, vouchers, voucher lines and control totals. Two invented entities, 60 accounts, 3,000 vouchers over one invented year, amounts from 5 to 6,000 credits. Each voucher has a stable ID and an increasing change number. Add switches that simulate: a missing month, a deleted voucher, a back-dated edit, a duplicate batch, an unbalanced voucher, a renamed account and a connection that drops midway.

PIPELINE
1. Read-only extractor with retry, backoff and a page limit.
2. Raw schema: payload, entity_id, source_id, batch_id, loaded_at.
3. Clean schema: entities, accounts, vouchers, voucher_lines with keys and constraints.
4. Upsert on entity_id plus source_id.
5. History load by month, then incremental load by change number.
6. Scheduled ID comparison to find deletions. Mark them deleted, never remove them.
7. Checks: vouchers balance to zero, month counts and totals match, account roll-forward matches.
8. Status by entity and month: GREEN, AMBER or RED with a reason.
9. A repair command that reloads only selected months.

STACK
Python or Go, Postgres in Docker, SQL migrations and a simple status page. Keep credentials in environment variables with an example file.

TESTS
- Loading the same batch twice gives the same row counts.
- Each simulated fault turns the right month amber or red.
- Repair returns it to green.
- A failed sync leaves the last good data usable.
Include a README, a data model diagram and a short failure guide.
```

[All guides](../README.md#guides)
