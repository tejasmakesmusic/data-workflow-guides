# Write one rulebook for people and AI

Give each rule an ID, a reason and an owner, and make AI tasks read from it.

## Start small

Next time you correct an AI answer or a colleague's report, write the rule down. If you correct it twice, it needed a rule.

## The problem

Recurring reports depend on small decisions: which date counts, how a status is assigned, what to do with a blank. These decisions are usually made once in a conversation and then forgotten.

AI assistants make the gap more obvious. They will follow a rule perfectly if it is written down. If it is not, they fill the space with a reasonable guess, which may differ next month.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Past decisions in messages and notes | The actual rules | Contradictions, missing dates |
| Existing reports | Rules hidden in formulas | Exceptions with no explanation |
| Correction history | Where outputs went wrong | Fixes made without a reason |
| Owners | Final say on definitions | Unclear ownership |

## Steps

1. **Collect rules from finished work.** People recall the exceptions better when looking at an example.
2. **Give each rule an ID.** Reports and instructions can then cite it.
3. **Write the rule, the reason, the owner and the start date.** A rule without a reason is hard to change safely.
4. **Resolve conflicts with the owner.** The registry should hold one current answer.
5. **Separate rules from procedures.** A rule says what is true. A procedure says what to do next.
6. **Build small AI instruction files for repeated tasks.** Each reads the registry first, so no rule is copied.
7. **Turn rules into tests where possible.** A tested rule does not depend on anyone remembering it.
8. **Log each correction.** If the same correction appears twice, the registry has a gap.

```mermaid
flowchart TD
  A[Past decisions] --> B[Draft rule]
  B --> C{Owner agrees?}
  C -->|No| B
  C -->|Yes| D[Versioned registry]
  D --> E[AI task instructions]
  D --> F[Automated tests]
  E --> G[Draft output]
  F --> H{Checks pass?}
  G --> H
  H -->|Yes| I[Human approval]
  H -->|No| J[Correction log]
  I -->|Corrected| J
  J --> B
```

## The rules inside it

- **One current version.** A changed rule closes the old one with an end date. Nothing is overwritten.
- **Effective dates.** A report uses the rule that applied to its period.
- **Priority.** A specific rule beats a general one. If two rules of equal weight conflict, the task stops and asks.
- **Change control.** Changes that affect a published number need the owner’s approval.
- **Permission levels.** Each task states what the assistant may read, draft or change. Sending and publishing stay with a person.
- **Edge cases.** A new case with no rule, a one-off exception, a retired owner and a rule that cannot be tested.

## What you end up with

| Part | Contents |
| --- | --- |
| Rules | ID, statement, reason, owner, dates and test |
| Definitions | Terms and measures |
| Owners | Who decides what |
| Change log | What changed, when and why |
| Task instructions | Goal, inputs, steps, checks, limits and output format |
| Open questions | Cases waiting for a decision |

## Choices, and what they cost

- **One shared rules file.** All tasks depend on it, so a bad edit spreads quickly. Version control and tests reduce that risk.
- **Small task files.** They are easier to check than one long prompt. The downside is choosing the right one each time.
- **Stop and ask.** It interrupts the work and avoids a confident wrong answer.
- **Spreadsheet for people, structured file for machines.** Both come from one source so they cannot drift.

## Practice data

Invented data only, and labelled SYNTHETIC. All rules and ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| rules | rule\_id, statement, reason, owner\_role | text | 25 rules for a fictional bike hire shop |
| rules | start\_date, end\_date, version | date, date, integer | Two made-up years |
| definitions | term, meaning, formula | text | 15 terms |
| rentals | rental\_id, customer\_id, start, finish, amount, status | mixed | 500 rows, 5 to 90 credits |
| corrections | correction\_id, rule\_id, note | text | 20 rows |

**Mistakes to plant, so you can see whether the checks work:** two conflicting rules, an expired rule still in use, a rule with no owner, an undefined term, a rental with no matching rule and a repeated correction.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a demo rules registry for a fictional bike hire shop, plus AI task instructions that use it. Everything must be invented and labelled SYNTHETIC.

PART 1: REGISTRY
- rules.yaml with 25 rules: rule_id, statement, reason, owner_role, start_date, end_date, version, scope, test_name.
- definitions.yaml with 15 terms and formulas.
- A script that validates both files and creates a readable Excel workbook with tabs Rules, Definitions, Owners, Change log and Open questions.
Plant: two conflicting rules, one expired rule, one rule without an owner, one undefined term.

PART 2: DATA
- rentals: rental_id, customer_id, start, finish, amount (5 to 90 credits), status. 500 rows. Include late returns, cancellations, blanks and one case no rule covers.

PART 3: TASK INSTRUCTIONS
Write three Markdown instruction files: monthly summary, data check and customer reply draft. Each must have goal, inputs, prerequisites, steps, rule IDs used, checks, permission limits, output format and when to stop and ask. They must refer to rules by ID and never restate them.

PART 4: RUNNER
A Python script that calculates the monthly summary in code using rules in force for that month, runs the tests and produces a draft. An LLM may write the commentary only. Provide a template fallback when no LLM is available. Nothing is sent or published.

TESTS
- A change to a rule creates a new version and keeps the old one.
- Reports for an earlier month use the earlier rule.
- Conflicts and uncovered cases stop the run with a clear question.
- Every number in the draft traces to code output and a rule ID.
Add a README explaining rules versus procedures.
```

[All guides](../README.md#guides)
