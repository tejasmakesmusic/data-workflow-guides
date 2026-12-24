# Explain why the margin moved

Split a change in margin into what was sold and how well each product did.

## Start small

Before explaining a margin change, work out each product's share of sales in both periods. If the shares moved, start there.

## The problem

A company can improve the margin of every segment and still see its total margin fall. It happens when more revenue comes from a lower-margin segment.

A side-by-side table shows that margins changed but does not show which effect mattered. People then argue from the segment they know best.

## What you need

| Source | What it gives | Typical data quality issues |
| --- | --- | --- |
| Revenue by segment | Weights for each period | Changed segment names |
| Direct cost by segment | Segment margin | Costs in the wrong segment |
| Segment map | Same grouping in both periods | New or closed segments |
| Period settings | Base and comparison period | Actual mixed with estimate |

## Steps

1. **Use the same segment map for both periods.** A naming change must not look like a mix change.
2. **Calculate each segment’s revenue share and margin.** These are the only two drivers of the total.
3. **Reproduce the reported total margin.** The bridge should start from an agreed number.
4. **Calculate the mix effect.** Change shares while holding base margins constant.
5. **Calculate the rate effect.** Change margins while using comparison-period shares.
6. **Check that the two effects equal the full movement.** There should be no residual.
7. **Handle new and closed segments openly.** They have no margin in one period.
8. **Explain the result in words.** A correct bridge still needs one clear sentence.

```mermaid
flowchart TD
  A[Revenue and cost] --> B[One segment map]
  B --> C[Shares and margins]
  C --> D[Base margin]
  D --> E[Mix effect]
  E --> F[Rate effect]
  F --> G[Comparison margin]
  G --> H{No residual?}
  H -->|No| B
  H -->|Yes| I[Chart and explanation]
```

## The rules inside it

- **Total margin** is the sum of each segment’s revenue share times its margin.
- **Mix effect** is the change in share times the segment’s base margin.
- **Rate effect** is the change in margin times the segment’s comparison share.
- **Relative mix view.** To show whether a segment pulled the total up or down, use its base margin less the total base margin. The sum is unchanged.
- **Order matters.** This method places the combined effect in rate. State that choice.
- **Units.** Use percentage points for the bridge, not percent change.
- **Edge cases.** Zero revenue, negative margin, new segments, closed segments and one-off costs.

## What you end up with

| Tab | Contents |
| --- | --- |
| Summary | Waterfall chart and three-sentence explanation |
| Inputs | Revenue and cost by segment and period |
| Calculation | Shares, margins, mix effect and rate effect |
| Trend | Margin by quarter |
| Checks | Total tie-out and residual |
| Method | Formula, order choice and small worked example |

## Choices, and what they cost

- **Two effects, not three.** It is easier to explain. The cost is an ordering choice that must be disclosed.
- **Segment level instead of customer level.** It keeps the story clear and may hide movement inside a segment.
- **Formulas on the page.** Reviewers can test the maths. A script would be shorter but less open.
- **Words beside the chart.** Many readers misread waterfalls without a sentence.

## Practice data

Invented data only, and labelled SYNTHETIC. All ranges are invented for a fictional furniture retailer.

| Table | Column | Type | Invented range |
| --- | --- | --- | --- |
| sales | period, segment, revenue | mixed | 5 segments, 8 quarters, 2,000 to 50,000 credits |
| direct\_costs | period, segment, amount | mixed | 30% to 95% of revenue |
| segment\_map | source\_name, segment | text | 9 names mapped to 5 |

**Mistakes to plant, so you can see whether the checks work:** a renamed segment, one new segment, one closed segment, a cost in the wrong segment, a zero-revenue period and a total typed over a formula.

## Build it with AI

Paste this into a new chat or a coding tool such as Claude Code. It makes its own data, so don't attach any real files. [How to get a good result](../prompts/README.md).

```text
Build an Excel margin bridge for a fictional furniture retailer. Generate all data and label it SYNTHETIC.

DATA (fixed seed)
- sales: quarter, source_segment, revenue. Eight invented quarters, five final segments, values from 2,000 to 50,000 credits.
- direct_costs: quarter, source_segment, amount. Costs from 30% to 95% of revenue.
- segment_map: source_segment, segment. Nine source names map to five segments.
Plant: a renamed segment, a new segment, a closed segment, one misplaced cost, one zero-revenue period and one typed-over total.

CALCULATION
Let s0 and s1 be revenue shares and m0 and m1 be margins in the base and comparison periods.
- Total margin = sum(s x m).
- Mix effect = (s1 - s0) x m0.
- Rate effect = s1 x (m1 - m0).
- Also show relative mix effect = (s1 - s0) x (m0 - total m0). It must sum to the same total mix effect.
- For a new segment with no base margin, show it separately as NEW and document the choice.
- Results are in percentage points.

OUTPUT
Tabs: Summary, Inputs, Segment map, Calculation, Trend, Checks, Method. Users choose the base and comparison quarters from dropdowns. Summary has a waterfall chart and three generated sentences that take values from cells.

TESTS
- Base margin + mix + rate + new or closed effects = comparison margin.
- Residual is zero within rounding.
- Changing a segment name does not create a mix effect after mapping.
- A two-segment example worked by hand gives the same answer.
- No formula errors when revenue is zero.
Add a one-page explanation for readers who do not work in finance.
```

[All guides](../README.md#guides)
