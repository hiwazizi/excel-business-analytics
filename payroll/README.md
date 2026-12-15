# Workforce pay

An operations lead comparing overtime pressure across departments can use this 2025 simulation to compare annual performance and investigate individual records.

[Download the workbook](payroll.xlsx?raw=true) · [Portfolio index](../README.md)

![Workforce pay dashboard exported from Excel](dashboard.png)

## What stands out

Managers had the highest overtime dollars at $77,897.25. Specialists had the highest overtime share at 5.57% of gross pay, just above managers at 5.51%.

**Suggested action.** Check weekly schedules in both groups before changing staffing. Compare hours alongside dollars because wage rates differ. Account for four versus five weekly pay dates when comparing months.

## Two-minute walkthrough

1. Open in desktop Excel. Set Dashboard B4 to **All** and compare the monthly chart with the group breakdown. The highlighted ratio is the largest, which may signal a cost concern.
2. Select **Retail**. Follow the monthly values to Analysis rows 2–13 and the groups to rows 17–21. SUMIFS applies the selected segment to both views.
3. Inspect Records. Columns A–D hold month, segment, group and key. Sheet filters only hide rows. B4 controls the report. Use a copy for the test below, then close without saving.
4. Compare the largest dollar amount with the largest percentage. Point out that the difference between the two leading shares is small.

## Data and calculation rules

The generator assigned 80 fictional employee IDs to four departments and five job families. Each has 52 Friday pay dates. Typical weeks draw 31 to 45 hours with five extra hours in November and December. Occasional bonuses are $150. All records are synthetic. Reference column C is the editable lookup input. The report uses fixed source ranges. Extend those ranges before adding rows.

E records weekly hours, F looks up hourly rate, G holds bonus and H is week ending. I pays up to 40 hours, J pays excess hours at 1.5 times the rate, K adds I, J and bonus, and L subtracts a fictional 12% deduction rounded per payment. OT share divides total J by total K.

## Reconciliation and edge case

Base pay of $4,531,164.50 plus $257,870.25 overtime and $45,000 bonuses equals $4,834,034.75 gross. Net is $4,253,950.58. These invented rules are solely for analysis and have no payroll compliance application.

In Records E2, 40 hours gives zero overtime. At 41 hours J2 pays exactly 1.5 times the hourly rate.

The saved workbook was reopened and recalculated in Microsoft Excel. All five B4 states were tested, both chart series responded, and an unknown key produced #N/A as expected. An independent check covered row calculations, lookup values, monthly totals and group ratios. [Repeat the saved-value check](../verify.py).

## Learning history

The original payroll exercise used five weekly blocks. This version separates regular pay and overtime within a full year and ties each payment to a week-ending date. AI assisted with the expanded scenario, data, formulas, dashboard, testing and write-up. The course data remains private.
