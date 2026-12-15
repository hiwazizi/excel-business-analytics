# Fleet operating costs

A dispatcher reviewing depot costs and mileage allocations can use this 2025 simulation to compare annual performance and investigate individual records.

[Download the workbook](fleet.xlsx?raw=true) · [Portfolio index](../README.md)

![Fleet operating costs dashboard exported from Excel](dashboard.png)

## What stands out

Pickups cost $0.39 per mile compared with $0.28 for vans. The fleet recorded 297 over-limit vehicle-months and 74 high service bills. A vehicle can appear in multiple months.

**Suggested action.** Review pickup service records by depot before moving compatible work to vans. Compare routes and payload first. The model cannot establish whether the two classes can substitute for each other.

## Two-minute walkthrough

1. Open in desktop Excel. Set Dashboard B4 to **All** and compare the monthly chart with the group breakdown. The highlighted ratio is the largest, which may signal a cost concern.
2. Select **Harbor**. Follow the monthly values to Analysis rows 2–13 and the groups to rows 17–21. SUMIFS applies the selected segment to both views.
3. Inspect Records. Columns A–D hold month, segment, group and key. Sheet filters only hide rows. B4 controls the report. Use a copy for the test below, then close without saving.
4. Start with pickup cost per mile. Filter Records by pickup and a service flag of 1, then explain why monthly exceptions cannot be counted as distinct vehicles.

## Data and calculation rules

The simulation assigns 80 vehicles to four depots and five classes, with 12 observations each. Monthly miles vary around class allowances. Fuel cost scales with mileage and class. Occasional service bills range from $600 to $1,800. All records are synthetic. Reference column C is the editable lookup input. The report uses fixed source ranges. Extend those ranges before adding rows.

E records miles, F looks up monthly allowance, G records service and H fuel. I carries miles into the report. J adds service and fuel. K flags miles strictly above allowance. L flags service bills of at least $600. Cost per mile divides total J by total I.

## Reconciliation and edge case

Operating costs of $460,038.85 divided by 1,387,838 miles give $0.3315 per mile. Depreciation, insurance and labor are excluded. The mileage test is an internal policy indicator.

V001 has a 1,200-mile allowance. In Records E2, 1,200 gives zero in K2 and 1,201 gives one.

The saved workbook was reopened and recalculated in Microsoft Excel. All five B4 states were tested, both chart series responded, and an unknown key produced #N/A as expected. An independent check covered row calculations, lookup values, monthly totals and group ratios. [Repeat the saved-value check](../verify.py).

## Learning history

The original inventory decoded IDs and checked a mileage threshold. This edition measures monthly use and separates fuel from service expense. AI assisted with the expanded scenario, data, formulas, dashboard, testing and write-up. The course data remains private.
