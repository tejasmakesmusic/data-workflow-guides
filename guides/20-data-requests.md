# Handle repeat data requests once

Keep a register, a template and the exact version you sent.

## Start small

Start a sheet with one line per request: who, why, which period, when sent. Save the file you sent, not the one you keep editing.

## The problem

People outside a team often ask for similar information in slightly different formats. Each request starts as a one-off. Months later, nobody is sure which version was final, what date it covered or whether the same definition was used last time.

The work is partly analysis and partly memory. A good system makes the memory reliable.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Request message | Need, format and deadline | Unclear purpose or period |
| Past packs | Reusable structure | Several files called final |
| Current data | New values | Provisional status |
| Access rules | Who may receive what | Exceptions held in messages |

## Steps

1. **Record the request in one line.** It gets an ID, owner, purpose and due date.
2. **Clarify period, definitions and format.** Early questions prevent rebuilding.
3. **Check whether it was answered before.** Consistency matters as much as speed.
4. **Check permission before preparing the pack.** The requested detail may need to be reduced.
5. **Create the standard folder.** The brief, build files, released copy and old versions stay apart.
6. **Fill a template from approved data.** Labels, units and definitions are already present.
7. **Run a release check.** It covers totals, hidden content, links, comments and recipient.
8. **Save the exact version sent.** The working file may continue to change.
9. **Update the template after feedback.** The next request should be easier.

```mermaid
flowchart TD
  A[New request] --> B[Register entry]
  B --> C{Need is clear?}
  C -->|No| D[Ask questions]
  D --> C
  C -->|Yes| E{Permission confirmed?}
  E -->|No| F[Approval or reduced scope]
  F --> E
  E -->|Yes| G[Template and data]
  G --> H[Release check]
  H --> I[Person sends]
  I --> J[Exact version saved]
  J --> K[Template updated]
```

## The rules inside it

- **Request ID.** It appears in the folder, file and register.
- **Data cut-off.** Every pack states its period and extraction date.
- **Consistency check.** Compare repeated measures with the last version sent. Explain any change.
- **Permission check.** Match recipient, purpose and detail level. Stop if the answer is unclear.
- **File check.** Look for hidden tabs, comments, external links, personal data and source file paths.
- **Status.** New, waiting, building, review, sent or closed.
- **Edge cases.** Forwarded requests, urgent deadlines, changed scope, corrected packs and data that cannot be shared.

## What you end up with

| Part | Contents |
| --- | --- |
| Register | ID, purpose, period, owner, status and sent date |
| Request folder | Brief, build files, released copy and old versions |
| Template | Cover, definitions, data and notes |
| Release checklist | Data, permission, privacy and file checks |
| Reuse guide | Which template fits which question |

## Choices, and what they cost

- **A sheet instead of a ticketing system.** It is easy to adopt. Reminders and permissions are limited.
- **One standard folder.** Small requests carry a little extra structure and become easier to find later.
- **Template with fixed definitions.** It limits custom presentation and improves consistency.
- **A person sends the file.** Automation prepares the pack but does not decide who receives it.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional community sports centre.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| requests | request\_id, received\_date, requester\_role, purpose, due\_date, status | mixed | 45 rows |
| request\_items | item\_id, request\_id, measure, period, detail\_level | text | 120 rows |
| access\_rules | requester\_role, measure, detail\_level, allowed | mixed | 60 rules |
| packs | pack\_id, request\_id, version, file\_name, sent\_date | mixed | 70 rows |
| data | month, activity, visits, income | mixed | 10 to 2,000 visits, 50 to 9,000 credits |

**Mistakes to plant, so you can see whether the checks work:** a missing period, two final files, a measure that changed, a request without permission, a hidden comment, an old template and a sent file with no record.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a data request system for a fictional community sports centre. Generate all data and label it SYNTHETIC.

DATA
- requests: request_id, received_date, requester_role, purpose, due_date, owner_role, status. 45 rows.
- request_items: item_id, request_id, measure, period, detail_level. 120 rows.
- access_rules: requester_role, measure, detail_level, allowed. 60 rows.
- packs: pack_id, request_id, version, file_name, sent_date, file_hash. 70 rows.
- activity: month, activity, visits from 10 to 2,000, income from 50 to 9,000 credits.
Plant: missing period, two final versions, changed measure, unauthorised request, hidden comment, outdated template and unrecorded sent file.

BUILD
1. Excel register with dropdowns, due-date status and a dashboard.
2. Script that creates four subfolders for a request ID: brief, build, released and old.
3. Reusable Excel data pack template with cover, definitions, data and notes.
4. Permission check. If a rule is missing, stop and request approval.
5. Consistency report comparing repeated measures with the last sent pack.
6. Release check for formula errors, hidden tabs, comments, external links and missing labels.
7. Hash the sent version so later changes can be detected.
Do not build automatic sending.

TESTS
- An unauthorised item cannot reach READY.
- A missing period creates a question.
- A changed value is shown with old and new results.
- The sent copy never changes after release.
- All planted issues are reported.
Provide the workbook, scripts, sample folders, checklist and README.
```

[All guides](../README.md#guides)
