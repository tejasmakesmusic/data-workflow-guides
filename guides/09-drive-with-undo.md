# Tidy a shared drive, with an undo button

Suggest moves, wait for approval, log everything and be able to put it all back.

## Start small

List every file with its folder before you move anything. That list is your undo button.

## The problem

Work drives grow without a plan. Files sit at the top level, copies have names like “final 2” and only the author knows which version matters.

The obvious fix is to drag files into folders. That is risky at scale. There is no preview, no record of the original location and no simple way back. People are right to worry about losing something.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| File list | Name, type, owner, dates and parent folder | Shortcuts, missing owners |
| Sharing details | Who can open each file | Permissions set on single files |
| File content | Purpose when the name is unclear | Empty or restricted files |
| Folder plan | Agreed structure and naming | Overlapping categories |

## Steps

1. **Take a full inventory.** It shows the scale and becomes the recovery record.
2. **Agree the folder plan before moving anything.** Otherwise the mess only changes shape.
3. **Suggest a destination by rule.** Clear names and types can be sorted safely.
4. **Open unclear files or leave them for a person.** Guessing from a vague name causes most mistakes.
5. **Put every proposed move in an approval sheet.** People can sort, edit and reject.
6. **Apply only approved rows in batches.** Scripts have time limits and may stop midway.
7. **Log the old and new location.** The log makes undo possible.
8. **Archive before deleting.** Deletion is a separate decision.
9. **Check the result against the inventory.** Every file must still be found somewhere.

```mermaid
flowchart TD
  A[Full inventory] --> B[Rules suggest location]
  B --> C{Clear match?}
  C -->|No| D[Person decides]
  C -->|Yes| E[Approval sheet]
  D --> E
  E --> F{Approved?}
  F -->|No| G[Leave in place]
  F -->|Yes| H[Move in batches]
  H --> I[Move log]
  I --> J[Check against inventory]
  I --> K[Undo selected run]
```

## The rules inside it

- **Stable IDs.** Track files by ID because names and locations change.
- **Rule priority.** Exact rules run first, broad rules last. The matched rule is shown beside each suggestion.
- **Status.** Proposed, approved, moved, failed or undone. A rerun skips finished rows.
- **Naming.** Subject, period and status in a fixed order, with unsafe characters removed.
- **Undo.** Reverse the selected run from last move to first.
- **Sharing check.** Record permissions before and after a move.
- **Edge cases.** Shortcuts, files owned by others, duplicate names, items in several places, open files and script timeouts.

## What you end up with

| Tab | Contents |
| --- | --- |
| Start | Steps, status and last run |
| Folder plan | Path, purpose and naming example |
| Rules | Pattern, destination and priority |
| Plan | Proposed move, reason and approval |
| Move log | Run ID, file ID, old place and new place |
| Exceptions | Failed or unclear items |

## Choices, and what they cost

- **A spreadsheet as the control panel.** No new software is needed. It is less polished than an app.
- **Approval for each move.** It is slower at first and builds trust. Clear rules can be approved in groups.
- **Archive first.** Storage use stays higher for a while.
- **Shallow folders where possible.** Deep folders look tidy and are hard to browse.

## Practice data

Invented data only, and labelled SYNTHETIC. All files and ranges are invented.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| files | file\_id, name, type, owner, modified, parent\_id | mixed | 400 dummy files |
| folders | folder\_id, name, parent\_id | text | 35 folders |
| permissions | file\_id, person\_role, access | text | 600 rows |
| rules | pattern, destination, priority | mixed | 25 rules |

**Mistakes to plant, so you can see whether the checks work:** identical names in different folders, empty files, unclear names, shortcuts, files owned by someone else, unsafe characters, a file matching two rules and a run that stops halfway.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build a safe file organiser as a Google Apps Script bound to a Google Sheet. It must work only inside one demo folder chosen in Settings. Use dummy files that you create. Label the sheet SYNTHETIC DEMO.

SETUP
Write a function that creates 400 small dummy files in 35 messy folders with invented names. Include duplicate names, empty files, unclear names, shortcuts, unsafe characters and names that match two rules.

TABS
Start, Settings, Folder plan, Rules, Inventory, Plan, Move log, Exceptions.

MENU
1. Build inventory: file ID, name, type, owner, modified date, path and permissions summary.
2. Suggest moves: apply rules by priority and show the matched rule and reason.
3. Apply approved moves: only rows marked Y. Work in batches, save progress and resume after a timeout.
4. Check results: every inventory ID must still exist and permissions must be compared.
5. Undo a run: use the run ID and reverse the moves in the opposite order.

SAFETY RULES
- No delete function.
- Never touch anything outside the demo folder.
- Track by file ID, never by name.
- If two rules of equal priority match, send to Exceptions.
- Log each move before and after it happens.
- A rerun must not move a completed file again.

TESTS
- Inventory count is the same before and after.
- An unapproved row never moves.
- Undo restores every original parent folder.
- A simulated timeout resumes without duplicates.
Provide complete code, setup steps, a short user guide and a list of known limits.
```

[All guides](../README.md#guides)
