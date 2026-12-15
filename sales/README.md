# Sales profitability

A merchandising manager deciding which categories to promote can use this 2025 simulation to compare annual performance and investigate individual records.

[Download the workbook](sales.xlsx?raw=true) · [Portfolio index](../README.md)

![Sales profitability dashboard exported from Excel](dashboard.png)

## What stands out

Computing generated $655,339 of the $1,177,488 in revenue, yet earned only 19.9% gross margin. Storage earned 34.7% on $97,830.

**Suggested action.** Check whether selective storage bundles could improve contribution without displacing profitable computing sales. Compare incremental profit after commissions in a trial. The sample contains no evidence of customer response.

## Two-minute walkthrough

1. Open in desktop Excel. Set Dashboard B4 to **All** and compare the monthly chart with the group breakdown. The highlighted ratio is the largest, which may signal a cost concern.
2. Select **North**. Follow the monthly values to Analysis rows 2–13 and the groups to rows 17–21. SUMIFS applies the selected segment to both views.
3. Inspect Records. Columns A–D hold month, segment, group and key. Sheet filters only hide rows. B4 controls the report. Use a copy for the test below, then close without saving.
4. Explain why the largest source of revenue has the lowest margin. Show how the threshold uses unit price while the payout uses line profit.

## Data and calculation rules

Each row is a sale line for one of 25 product keys across four regions. A seeded generator sampled one to six units, discounts of 0%, 5%, 10% or 15%, and category-based prices with costs around 53% to 84% of list. November and December have deliberately higher volumes. All records are synthetic. Reference column C is the editable lookup input. The report uses fixed source ranges. Extend those ranges before adding rows.

E is quantity, F looks up list price, G records unit cost and H holds the discount. I is discounted revenue. J subtracts quantity times cost. K pays 20% of positive gross profit when the discounted unit price exceeds $50, otherwise 10%. L subtracts K from J. Gross margin divides summed J by summed I.

## Reconciliation and edge case

Gross profit of $288,441 less $57,320.95 in commissions leaves $231,120.05 after fees. Overhead, returns and taxes are excluded.

For P001 in row 2, five units at $50 with $35 cost produce $75 gross profit and $7.50 commission. Changing Reference C2 to $50.01 moves commission to $15.01.

The saved workbook was reopened and recalculated in Microsoft Excel. All five B4 states were tested, both chart series responded, and an unknown key produced #N/A as expected. An independent check covered row calculations, lookup values, monthly totals and group ratios. [Repeat the saved-value check](../verify.py).

## Learning history

The original exercise calculated price less cost and a tiered commission. This edition adds quantities, discounts, a product catalog and regional comparisons. AI assisted with the expanded scenario, data, formulas, dashboard, testing and write-up. The course data remains private.
