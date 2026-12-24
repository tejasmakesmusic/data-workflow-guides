# 4. Try to break it

Use a new chat, so it isn't marking its own work. Share the code and the practice data, not real data.

```text
You are reviewing a tool that someone else built. Your job is to find out where it gives a wrong answer without saying so. Run the code. Don't rely on reading it.

1. Say in one sentence what the tool promises.
2. Work out three results by hand, from the raw data, and compare them with the tool's.
3. Then try to fool it:
   - the same file twice
   - an empty file, and a file with one row
   - a column renamed or moved
   - amounts that are zero, negative or huge
   - dates in another format, or in the wrong year
   - two things with nearly the same name
   - a missing month
   - a change to something already closed
4. For each one, record: what I did, what it said, what it should have said.
5. Sort the problems: WRONG AND SILENT first, then CRASHES, then CONFUSING.

Finish with:
- the worst problem and the smallest change that fixes it
- one check to add so that problem can't return unnoticed
- anything you couldn't test, and why

If you found nothing wrong, tell me what you tried, so I can judge whether that was enough.
```
