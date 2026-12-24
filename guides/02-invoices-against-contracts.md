# Check invoices against contracts

Let AI read the terms into fixed fields, then let ordinary code do the comparing.

## Start small

Pick five contracts. Write the rate, start date and end date in a sheet with the page number for each. Compare them with the last invoice.

## The problem

In project-based businesses, the agreed terms live in documents and the invoices live in a finance system. Comparing them by hand is slow, so it tends to happen on a sample or after a dispute.

The comparison has two very different halves. Reading a contract is a language task. Checking whether an amount matches is arithmetic. Giving both to an AI model makes the arithmetic untrustworthy, and giving both to code makes the reading impossible.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Client contracts | Rates, milestones, dates, caps | Scans, amendments, several versions |
| Supplier contracts | Agreed cost and terms | Different layout for each supplier |
| Client and supplier invoices | Amount, period, reference | Missing contract reference |
| Project master | Links client, supplier and project | Aliases and duplicate records |

## Steps

1. **List every document and its version.** An old version gives a confident wrong answer.
2. **Define a fixed set of fields before extracting.** It stops the model choosing its own structure each time.
3. **Extract terms with the page and a short evidence note.** A reviewer can check a field without rereading the contract.
4. **Validate the extracted fields.** Bad types, missing dates and impossible values are caught before any comparison.
5. **Link contracts to invoices in code.** Links must be repeatable.
6. **Run each check as a separate rule.** One rule per question keeps results explainable.
7. **Sort findings by type.** Timing differences, data gaps and real mismatches need different people and different urgency.
8. **Turn each finding into a question.** The output should start a conversation, not accuse anyone.

```mermaid
flowchart TD
  A[Contract files] --> B[Version check]
  B --> C[AI extracts fixed fields]
  C --> D{Fields valid?}
  D -->|No| E[Human correction]
  E --> F[Approved terms]
  D -->|Yes| F
  G[Invoices] --> H[Code links and compares]
  F --> H
  H --> I{Type of difference}
  I --> J[Timing]
  I --> K[Missing data]
  I --> M[Needs a decision]
  M --> N[Question list]
```

## The rules inside it

- **Rate check.** Invoiced quantity times agreed rate should equal the invoiced amount within a tolerance.
- **Milestone check.** Each due milestone should have an invoice or a recorded reason for not having one.
- **Term check.** Service dates should fall within the contract dates, including amendments.
- **Margin check.** Compare the margin implied by the client and supplier contracts with the margin implied by the invoices.
- **Duplicates.** Flag the same party, period and amount appearing twice.
- **Edge cases.** Partial months, credit notes, renewals by email, several currencies and one supplier invoice covering many projects.
- **No contract found** is its own result. It is never treated as a pass.

## What you end up with

| Tab | Contents |
| --- | --- |
| Overview | Count of findings by type and status |
| Questions | One plain question per finding with evidence |
| Comparison | Agreed and invoiced values side by side |
| Terms | Extracted fields with page and confidence |
| Data gaps | Missing contracts, references and links |
| Timing only | Differences expected to clear later |

## Choices, and what they cost

- **AI reads and code decides.** It needs more setup than asking a model to audit everything, but two runs on the same terms give the same findings.
- **Evidence for every field.** Extraction is slower and review is much faster.
- **Timing differences sit apart.** This keeps the main list short. The risk is hiding a real issue, so old timing items move back to the main list.
- **Questions instead of verdicts.** Contracts have context that a file does not show.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| contracts | contract\_id, party\_type | text | C-01 to C-30, client or supplier |
| contracts | start\_date, end\_date | date | Two made-up years |
| contracts | unit\_rate | decimal | 10 to 90 credits |
| contracts | document\_text | text | One to two generated pages |
| milestones | milestone\_id, due\_date, amount | text, date, decimal | 500 to 5,000 credits |
| invoices | invoice\_id, contract\_id | text | IN-001 upwards |
| invoices | quantity, amount, service\_month | decimal, decimal, month | 1 to 200 units |

**Mistakes to plant, so you can see whether the checks work:** a rate that differs from the contract, a missing milestone invoice, service after the end date, an amendment that changes the rate, a duplicate invoice, an invoice with no contract and a contract with an unclear date.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a demo that checks invoices against contract terms. All data must be synthetic, generated by you and labelled SYNTHETIC. Use invented party names such as Client A and Supplier B.

DATA
- 30 short contracts as text files, client and supplier. Vary the wording and layout. Include start and end dates, unit rate or milestones, and an amendment in 5 of them.
- contracts_truth: the correct terms, used only to score extraction.
- milestones: milestone_id, contract_id, due_date, amount (500 to 5,000 credits).
- invoices: invoice_id, contract_id, party_type, service_month, quantity, amount, reference. About 250 rows. Rates from 10 to 90 credits.
Plant: wrong rate, missing milestone invoice, service outside contract dates, rate changed by amendment, duplicate invoice, missing contract reference, unclear date, credit note.

PIPELINE
1. Register each document with its version and mark the latest valid one.
2. Extract fields into a fixed JSON schema: contract_id, party_type, start_date, end_date, unit_rate, milestones, amendment_of, evidence, page, confidence. Use an LLM if one is available. Otherwise use a rule-based parser behind the same interface.
3. Validate types, dates and required fields. Send failures to a correction file.
4. Compare in plain Python with one function per rule: rate, milestone, term, margin, duplicate, missing contract.
5. Label each result TIMING, DATA GAP or DECISION NEEDED.
6. Write one neutral question for each DECISION NEEDED item.
The LLM must never calculate amounts or decide the label.

OUTPUT
Excel workbook: Overview, Questions, Comparison, Terms, Data gaps, Timing only.

TESTS
- Every planted error is found and listed by type.
- Clean contracts produce no findings.
- Running the comparison twice on the same terms gives identical output.
- Missing contracts never appear as passed.
Report extraction accuracy by field. Add a README with limits.
```

[All guides](../README.md#guides)
