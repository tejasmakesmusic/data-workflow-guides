# Write an industry brief in three slides

Use public sources, one definition of the market and one message per slide.

## Start small

For each market size you find, write down what it includes and which year it covers. Drop the ones that don't match.

## The problem

Industry research is easy to collect and hard to reduce. Reports define markets differently, use different years and repeat numbers from one another. A deck can look well researched while comparing things that do not match.

The reader needs a clear view of the market and enough evidence to question it. They do not need every number you found.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Government statistics | Broad market and labour data | Slow updates, wide categories |
| Industry association reports | Sector size and trends | Definition or membership bias |
| Company filings | Reported company results | Different year ends and segments |
| Reputable news | Recent context | Secondary reporting |

## Steps

1. **Write the question for the deck.** It sets the boundary for research.
2. **Define the market.** Inclusions and exclusions must be clear before comparing numbers.
3. **Collect primary sources first.** Secondary articles help find the original but do not replace it.
4. **Record source, date, definition and unit.** A number without those details cannot be compared.
5. **Resolve conflicts.** Use one definition or show a range with the reason.
6. **Write three headline messages.** The slide count then follows the argument.
7. **Choose one visual for each message.** Extra charts compete with the main point.
8. **Check each figure against its source.** Do it again after rounding or rewriting.
9. **Add limits in plain language.** Readers should know what the data cannot show.

```mermaid
flowchart TD
  A[Research question] --> B[Market definition]
  B --> C[Public primary sources]
  C --> D[Source log]
  D --> E{Comparable data?}
  E -->|No| F[Align or explain]
  F --> D
  E -->|Yes| G[Three messages]
  G --> H[Slides]
  H --> I[Source and visual check]
  I --> J[Final deck]
```

## The rules inside it

- **Comparable basis.** Same geography, period, currency and category.
- **Growth.** Use compound growth only with clear start and end points.
- **Share.** The numerator must belong to the same market as the denominator.
- **Company comparison.** Note different financial years and business coverage.
- **Estimate label.** Separate reported values, forecasts and your own calculations.
- **Source priority.** Primary, then official summary, then reputable secondary source.
- **Edge cases.** Revised data, exchange rates, overlapping sectors, paywalled reports and missing recent years.

## What you end up with

| Slide | Contents |
| --- | --- |
| 1 | Market size and direction, one chart and three short facts |
| 2 | Structure of the market and main company groups |
| 3 | What is changing, what it may mean and what remains uncertain |
| Source page | Full references, definitions, access dates and calculations |

## Choices, and what they cost

- **Three slides.** The limit forces selection. Useful detail moves to notes.
- **Primary sources.** They take longer to read and are easier to defend.
- **One definition through the deck.** Some interesting numbers are left out because they do not match.
- **Neutral language.** It is less dramatic and more reliable than prediction.

## Practice data

SYNTHETIC practice data only. All ranges are invented. A public version should use current public sources instead.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| market | year, category, value, unit, source\_id | mixed | 6 years, 100 to 900 index points |
| companies | company\_code, year\_end, category, value | mixed | 12 fictional companies |
| trends | trend, evidence, direction, source\_id | text | 10 rows |
| sources | source\_id, type, title, date, definition | mixed | 15 fictional sources |

**Mistakes to plant, so you can see whether the checks work:** two market definitions, mixed currencies, a forecast shown as actual, an old source, one number copied incorrectly and a secondary source without an original.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Create a three-slide industry overview with a source page. The final version must use only current public information. If browsing is not available, build it with fictional SYNTHETIC data and mark every slide clearly.

TOPIC
Use the repairable home appliance industry unless I give another topic. Audience: a general business reader. Question: how large is the market, how is it structured and what is changing?

RESEARCH RULES
- Prefer government data, regulators, industry associations and company filings.
- Open and read each source used for a figure.
- Source log fields: source_id, title, publisher, publication_date, access_date, link, geography, period, currency, market_definition, exact_figure, page_or_section, value_type (REPORTED, FORECAST, MY CALCULATION).
- Do not combine numbers with different definitions. If sources conflict, explain why.
- Do not copy source text or charts. Paraphrase and draw original charts.
- Do not invent a number. Write NOT FOUND where evidence is missing.

SYNTHETIC FALLBACK
Generate six years of market index values, 12 fictional companies, 10 trends and 15 fictional sources. Plant mixed definitions, mixed currencies, forecast shown as actual, stale source and one copying error. Correct them in the clean version.

DELIVERABLES
1. Editable PowerPoint: market, structure, change and one source page.
2. Excel source log with calculations.
3. Short validation report.
Each slide has a full-sentence headline, one main visual, no more than 50 body words and source notes.

TESTS
- Every number has a source_id.
- Every source link works in the public version.
- Calculations can be repeated in Excel.
- Forecasts are labelled.
- Render slides and check for clipping, contrast and unreadable text.
```

[All guides](../README.md#guides)
