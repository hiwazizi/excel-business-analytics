# Excel for business decisions

Three interactive Excel studies explore a retailer's product mix, a fleet's operating costs and a workforce's overtime. Each uses **synthetic 2025 data** and US dollars. The figures illustrate decisions within these scenarios only.

| Management question | Explore | Workbook |
|---|---|---|
| Which category earns the most per dollar of sales? | [Sales profitability](sales/README.md) · 1,380 sale lines | [Sales.xlsx](sales/sales.xlsx?raw=true) |
| Which vehicles deserve a closer look? | [Fleet operating costs](fleet/README.md) · 960 vehicle-months | [Fleet.xlsx](fleet/fleet.xlsx?raw=true) |
| Where does overtime take the largest share of gross pay? | [Workforce pay](payroll/README.md) · 4,160 employee-weeks | [Payroll.xlsx](payroll/payroll.xlsx?raw=true) |

[![Excel sales dashboard with category margins and monthly revenue](sales/dashboard.png)](sales/README.md)

## Try a decision

Open a downloaded workbook in desktop Excel with automatic calculation enabled. Choose a segment in the blue **B4** cell. Both charts, the four headline figures and the breakdown update. Follow the Guide link for assumptions. Use a copy to test changes, then return to All for the published totals.

Each workbook uses exact-match VLOOKUP, SUMIFS, conditional calculations, a validated selector, native charts, conditional highlighting and filterable data. The previews come from Microsoft Excel's dashboard PDF exports with page margins cropped.

## Evidence and authorship

These are learning projects based on my beginner Excel exercises. AI assistance provided the expanded business scenarios, synthetic data generation, workbook implementation, validation and documentation. No course files, personal records or employer data are included.

Desktop Excel recalculated and reopened each file. A separate Python check reconciled the underlying records and summaries. To repeat the saved-value tests, use Python 3 with openpyxl installed and run `python verify.py` from this folder. The AI-assisted script reads the supplied workbooks. Use Excel for live changes and recalculation.
