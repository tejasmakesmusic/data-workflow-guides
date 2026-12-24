# Data workflow guides

Twenty guides to the data work that fills most weeks: matching invoices, moving accounts into a database, monthly reports, forecasts and decks. Each one explains the steps, the rules and the trade-offs, and ends with a prompt that builds it on invented data.

By [Tejaswa Sharma](https://t3jas.com), a data analyst in Gurugram.

## Where to start

- **You want to fix something you already do.** Open the guide closest to it and read "Start small". It takes a few minutes and needs no code.
- **You want to build it.** Copy the prompt at the end of the guide into an AI coding tool.
- **Your work isn't listed.** Use the [four general prompts](prompts/README.md). They help you find what to fix, write down the rules, build it and then try to break it.
- **You want to see finished code.** Run one of the examples below.

## Working examples

| Example | What it shows |
|---|---|
| [One number, three answers](examples/star-schema) | The same shop makes a loss of ₹1.1 crore or a profit of ₹37.5 lakh, depending on one join |
| [One customer was hiding the problem](examples/retention) | Growth of 113% becomes 67% when one customer is taken away |
| [Matching invoices when the numbers don't match](https://www.kaggle.com/code/tejaswasharma/matching-invoices-when-numbers-don-t-match) | Automatic matching goes from 57% to 87%, on Kaggle |

```bash
git clone https://github.com/tejasmakesmusic/data-workflow-guides.git
cd data-workflow-guides
pip install -r requirements.txt
python examples/star-schema/run.py
python examples/retention/run.py
```

## Guides

### Check that the numbers are right

| Guide | What it does |
|---|---|
| [Find the month hidden in an invoice](guides/01-invoice-month.md) | Work out which month an invoice is for, say how sure you are, and send the unclear ones to a person. |
| [Check invoices against contracts](guides/02-invoices-against-contracts.md) | Let AI read the terms into fixed fields, then let ordinary code do the comparing. |
| [Follow work from delivered to billed to paid](guides/03-delivered-billed-paid.md) | Match three sets of records and give every gap a reason. |
| [Explain why the margin moved](guides/04-margin-bridge.md) | Split a change in margin into what was sold and how well each product did. |
| [Keep growth and retention apart](guides/05-growth-and-retention.md) | Compare customers fairly by age, and see what one big customer is hiding. |

### Move and store data safely

| Guide | What it does |
|---|---|
| [Copy accounting data and prove it arrived](guides/06-accounting-to-postgres.md) | Move records into a database, then check every month against the source. |
| [Rebuild a messy ledger](guides/07-one-row-one-meaning.md) | Decide what one row means, give everything an ID and log every change. |
| [Turn a contract spreadsheet into an app](guides/08-spreadsheet-to-app.md) | Move informal rules into a proper database without losing what they mean. |
| [Tidy a shared drive, with an undo button](guides/09-drive-with-undo.md) | Suggest moves, wait for approval, log everything and be able to put it all back. |

### Report and present

| Guide | What it does |
|---|---|
| [Start a dashboard with definitions](guides/10-star-schema.md) | Say what one row means and write each measure down once, before drawing a chart. |
| [Run a monthly report that checks itself](guides/11-monthly-close.md) | Test files as they arrive and don't release the report until the checks pass. |
| [Put a reading view on a crowded P&L](guides/12-pnl-viewer.md) | Make a big sheet easy to read without making a second copy of the numbers. |
| [Drill into a number and keep the trail](guides/13-drill-down-trail.md) | Click from a total to the records behind it, and get the path written down. |
| [Give every number on a slide a source](guides/14-deck-with-sources.md) | Link each figure to a workbook cell so a correction reaches every slide. |
| [Write an industry brief in three slides](guides/15-industry-brief.md) | Use public sources, one definition of the market and one message per slide. |

### Plan ahead

| Guide | What it does |
|---|---|
| [Build a forecast people can question](guides/16-three-statement-forecast.md) | Keep every assumption on one sheet and let it flow through profit, balance sheet and cash. |
| [Keep cash and billing apart](guides/17-project-cash-flow.md) | Show when money really moves on each project, next to what was invoiced. |

### Work with AI and other people

| Guide | What it does |
|---|---|
| [Write one rulebook for people and AI](guides/18-rules-registry.md) | Give each rule an ID, a reason and an owner, and make AI tasks read from it. |
| [Turn an inbox into a task list](guides/19-inbox-to-tasks.md) | Find what each email thread needs now, and draft a reply without sending it. |
| [Handle repeat data requests once](guides/20-data-requests.md) | Keep a register, a template and the exact version you sent. |

## What they have in common

1. **Say what one row means** before adding anything up.
2. **Let AI read and let code count.** AI never decides an amount.
3. **Give every answer a reason** that a person can check.
4. **Send unclear cases to a person.** A question is cheaper than a quiet guess.
5. **Plant mistakes on purpose**, then see whether the checks find them.
6. **Keep the original**, log each change and be able to undo it.

## About the data

Every company, customer and number here is invented. The guides describe problems that are common to many businesses, not one in particular. The finance ones explain a method and aren't accounting advice.

[MIT licence](LICENSE). Use anything here, as long as you keep the copyright notice.
