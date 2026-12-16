# Task 2 - Analyze Sales and Margins

Simulated retail profitability project (SWYNEX Data Analyst Internship). All data is fictional practice data.

## Objective
Compute net sales and gross profit by month and category using retail-sales-raw-3.csv.

## Files
- `retail-sales-raw-3.csv` - supplied raw input
- `analyze.py` - cleaning, analysis and validation script (original-to-output workflow)
- `clean-sales.csv` - cleaned data (483 rows)
- `summary-month-category.csv` - net sales and gross profit by month and category
- `validation-results.csv` - validation cases
- `analysis-workbook.xlsx` - workbook with sheets: Summary, Validation, Assumptions, Clean_Data

## Setup
1. Install Python 3 and run: `pip install pandas openpyxl`
2. Place `retail-sales-raw-3.csv` where the path in `analyze.py` points (or edit `path`).
3. Run: `python analyze.py`

## Workflow (raw to output)
1. Load raw CSV (525 rows).
2. Trim and standardise category names (e.g. `home ` becomes `Home`).
3. Remove 25 duplicate rows.
4. Remove 8 rows with missing unit_price.
5. Remove 9 rows with invalid dates (483 clean rows remain).
6. Exclude 39 returned rows (returned = 1), leaving 444 rows for sales.
7. Net sales = sum(quantity x unit_price). Gross profit = net sales - sum(quantity x unit_cost). Gross margin % = gross profit / net sales.
8. Group by month and category and export results.

## Findings
- Total net sales: 699,180.00; total gross profit: 244,662.88; overall gross margin: about 34.99%.
- Highest net sales by category: Home (190,450). Lowest: Accessories (155,730).
- Highest net sales by month: March 2026 (150,400). Lowest: January 2026 (122,380).
- Highest gross margin: Home in February 2026 (41.39%). Lowest: Home in March 2026 (29.19%).
- Home has both the best and worst margins, so its margin varies the most month to month.

## Validation
| Test | Expected | Observed | Result |
|---|---|---|---|
| Net sales, Jan 2026 Office (manual recomputation) | 40500.0 | 40500.0 | PASS |
| Total gross profit (net sales - total cost) | 244662.88 | 244662.88 | PASS |
| Row count: clean rows = sales rows + returned rows | 483 | 483 | PASS |

Totals also reconcile: total net sales equals the sum of the summary table (699,180.00).

## Assumptions
- Returned rows are excluded from net sales and gross profit (per KPI definitions).
- Rows with missing unit_price or invalid dates are excluded, not estimated.
- Duplicates are exact duplicate rows.
- Months are taken from the date column (January to May 2026).

## Limitations
- Data is synthetic and small, so findings are for practice only.
- Excluding rows with missing prices may understate sales.
- Validation tests 1 and 2 reuse the same formulas as the script; an independent source would be stronger.