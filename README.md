![Data workflow guides: twenty everyday data jobs, how each one works, where it goes wrong, and a prompt that builds it](docs/banner.png)

Matching invoices, moving accounts into a database, monthly reports, forecasts, decks. Everyone's version is different, and the same things go wrong in all of them.

These twenty guides explain how each job works, the rules inside it and what the choices cost. Each one ends with a prompt you can paste into an AI tool, which builds the whole thing on invented data.

**[Pick a guide](#guides)** · **[Run an example](#see-one-working)** · **[Fix your own workflow](prompts/README.md)**

## See one working

### One number, three answers

A bike hire shop asks three simple questions. Each one has an easy answer that's wrong, and SQL gives it without an error.

![Three questions with a wrong and a right answer. How busy are the bikes: 42% or 19%. Does the shop make money: minus ₹1.1 crore or ₹37.5 lakh. What does an hour bring in: ₹69 or ₹64](docs/star-schema.png)

[See the tables, checks and queries](examples/star-schema)

### One customer was hiding the problem

Last year's customers are spending 113% of what they did. Take away one of them and it's 67%.

![Every customer as a square sized by spend. With the biggest customer, retention is 113%. Without it, 67%](docs/retention.png)

[See the four measures in SQL](examples/retention)

### A public file with twelve months missing

Six years of India's UPI, bank transfer, toll and ATM figures. The file looks complete, but twelve months are missing from the middle. Five SQL checks find the gaps and compare the days with the official totals.

[See the checks and SQL](examples/india-payments) or [open the dashboard](https://t3jas.com/tools/india-payments/)

### Run them yourself

You need Python 3.10 or newer. There's no database to set up.

```bash
git clone https://github.com/tejasmakesmusic/data-workflow-guides.git
cd data-workflow-guides
pip install -r requirements.txt
python examples/star-schema/run.py
python examples/retention/run.py
python examples/india-payments/run.py
```

<details>
<summary>What you'll see</summary>

![The output of the first two examples: eight checks passing, then each number worked out the wrong way and the right way](docs/output.png)

</details>

## How to use this

| You want to… | Do this |
|---|---|
| Improve something you already do | Open the closest guide and read **Start small**. It takes a few minutes and needs no code |
| Build it properly | Copy the prompt at the end of the guide into an AI coding tool |
| Fix a job that isn't listed | Use the [four general prompts](prompts/README.md) in order |
| Check work an AI did for you | Go straight to [Try to break it](prompts/4-try-to-break-it.md) |

```mermaid
flowchart LR
  A[Find what to fix] --> B[Write the rules down]
  B --> C[Build it on practice data]
  C --> D[Try to break it]
  D -->|It broke| B
  D -->|It held| E[Use real data]
```

## Guides

### Check that the numbers are right

| Guide | What it does | Built with |
|---|---|---|
| [Find the month hidden in an invoice](guides/01-invoice-month.md) | Work out which month an invoice is for, say how sure you are, and send the unclear ones to a person. | Python, Excel |
| [Check invoices against contracts](guides/02-invoices-against-contracts.md) | Let AI read the terms into fixed fields, then let ordinary code do the comparing. | Python, an AI model |
| [Follow work from delivered to billed to paid](guides/03-delivered-billed-paid.md) | Match three sets of records and give every gap a reason. | Excel or Sheets |
| [Explain why the margin moved](guides/04-margin-bridge.md) | Split a change in margin into what was sold and how well each product did. | Excel |
| [Keep growth and retention apart](guides/05-growth-and-retention.md) | Compare customers fairly by age, and see what one big customer is hiding. | SQL or Excel |

### Move and store data safely

| Guide | What it does | Built with |
|---|---|---|
| [Copy accounting data and prove it arrived](guides/06-accounting-to-postgres.md) | Move records into a database, then check every month against the source. | Postgres, Python |
| [Rebuild a messy ledger](guides/07-one-row-one-meaning.md) | Decide what one row means, give everything an ID and log every change. | Python, Excel |
| [Turn a contract spreadsheet into an app](guides/08-spreadsheet-to-app.md) | Move informal rules into a proper database without losing what they mean. | Next.js, Postgres |
| [Tidy a shared drive, with an undo button](guides/09-drive-with-undo.md) | Suggest moves, wait for approval, log everything and be able to put it all back. | Google Sheets, Apps Script |

### Report and present

| Guide | What it does | Built with |
|---|---|---|
| [Start a dashboard with definitions](guides/10-star-schema.md) | Say what one row means and write each measure down once, before drawing a chart. | SQL |
| [Run a monthly report that checks itself](guides/11-monthly-close.md) | Test files as they arrive and don't release the report until the checks pass. | Excel or Sheets |
| [Put a reading view on a crowded P&L](guides/12-pnl-viewer.md) | Make a big sheet easy to read without making a second copy of the numbers. | Google Sheets, Apps Script |
| [Drill into a number and keep the trail](guides/13-drill-down-trail.md) | Click from a total to the records behind it, and get the path written down. | Python, JavaScript |
| [Give every number on a slide a source](guides/14-deck-with-sources.md) | Link each figure to a workbook cell so a correction reaches every slide. | PowerPoint, Excel |
| [Write an industry brief in three slides](guides/15-industry-brief.md) | Use public sources, one definition of the market and one message per slide. | PowerPoint, public data |

### Plan ahead

| Guide | What it does | Built with |
|---|---|---|
| [Build a forecast people can question](guides/16-three-statement-forecast.md) | Keep every assumption on one sheet and let it flow through profit, balance sheet and cash. | Excel |
| [Keep cash and billing apart](guides/17-project-cash-flow.md) | Show when money really moves on each project, next to what was invoiced. | Excel |

### Work with AI and other people

| Guide | What it does | Built with |
|---|---|---|
| [Write one rulebook for people and AI](guides/18-rules-registry.md) | Give each rule an ID, a reason and an owner, and make AI tasks read from it. | YAML, Python |
| [Turn an inbox into a task list](guides/19-inbox-to-tasks.md) | Find what each email thread needs now, and draft a reply without sending it. | Python, an AI model |
| [Handle repeat data requests once](guides/20-data-requests.md) | Keep a register, a template and the exact version you sent. | Excel or Sheets |

## Six habits they all share

1. **Say what one row means** before adding anything up.
2. **Let AI read and let code count.** AI never decides an amount.
3. **Give every answer a reason** that a person can check.
4. **Send unclear cases to a person.** A question is cheaper than a quiet guess.
5. **Plant mistakes on purpose**, then see whether the checks find them.
6. **Keep the original**, log each change and be able to undo it.

## What's in each guide

Start small · The problem · What you need · Steps, with a diagram · The rules inside it · What you end up with · Choices and what they cost · Practice data, with mistakes to plant · The prompt

## Questions

**Do I need to know how to code?** Not for "Start small". For the prompts, it helps if you can run a script and read an error message.

**Can I use my own data?** Get it working on invented data first. Then run it on your own computer, if you're allowed to use that data that way.

**Have you built all twenty?** The three examples above are finished and tested here, and [a matching engine](https://www.kaggle.com/code/tejaswasharma/matching-invoices-when-numbers-don-t-match) is on Kaggle. The others are designs with a prompt. AI output varies, so check what it gives you.

**Is this accounting advice?** No. The finance guides explain a method. Ask an accountant how to treat your own figures.

## About

By [Tejaswa Sharma](https://t3jas.com), a data analyst in Gurugram. Every company, customer and number here is invented, and the problems are common to many businesses, not one in particular.

Found a mistake, or a step that didn't work? [Open an issue](https://github.com/tejasmakesmusic/data-workflow-guides/issues).

[MIT licence](LICENSE). Use anything here, as long as you keep the copyright notice.
