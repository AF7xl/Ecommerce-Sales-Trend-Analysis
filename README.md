# E-commerce Sales & Trend Analysis

A end-to-end data analysis project: cleaning a messy 6-month sales dataset, uncovering a significant hidden revenue trend, and delivering a client-ready dashboard and report.

## Business Problem

A small e-commerce home decor store had 6 months of sales data (~1,800 orders) sitting in a spreadsheet, but no clear visibility into:
- Which products were actually driving revenue
- Whether there were any sales trends or seasonality
- Which customer locations to prioritize for marketing

The raw data also had significant quality issues: duplicate orders, missing values, inconsistent text formatting, mixed date formats, and encoding errors.

## What I Did

**1. Data Cleaning (Python / pandas)**
- Removed 5 fully blank rows and 76 duplicate order entries (identified using business logic, not just exact row matching, since duplicate orders had different Order IDs)
- Standardized inconsistent text formatting (e.g. `Decor` / `DECOR` / `decor` → `Decor`)
- Fixed a currency-symbol encoding issue corrupting the `Unit_Price` column
- Parsed and standardized four different date formats found in the same column
- Recovered missing `Quantity` / `Total_Revenue` values algebraically where possible; flagged and excluded the one row that was unrecoverable
- Final dataset: 1,747 clean, verified records (down from 1,829 raw rows)

**2. Analysis (Python / pandas)**
- Revenue and quantity by product and category
- Monthly and day-of-week revenue trends
- Revenue by city and state

**3. Visualization (Power BI)**
- Interactive dashboard with KPI cards (Total Revenue, Total Orders, Average Order Value)
- Revenue by category and by city
- Monthly revenue trend line chart

**4. Reporting**
- Plain-English written report translating the analysis into business recommendations

## Key Finding

The monthly trend analysis revealed a **~80% drop in revenue starting in July**, sustained through the rest of the year — a signal the client had not identified from the raw spreadsheet. This was flagged as the priority issue in the final report, ahead of routine "top product" findings, since it affects the interpretation of everything else in the data.

## Results Summary

| Metric | Finding |
|---|---|
| Top category | Decor (₹73,947) |
| Top products | Table Lamp, Wall Mirror, Floor Rug |
| Revenue anomaly | ~80% drop from June to July, no recovery through December |
| Top market | Maharashtra (₹34,237), led by Mumbai & Pune |
| Top city | Delhi (₹18,941) |

## Files in this Repository

| File | Description |
|---|---|
| `messy_sales_data.csv` | Raw, uncleaned source data |
| `data_inspect.py` | Initial data inspection (structure, missing values, duplicates, consistency checks) |
| `data_cleaning.py` | Full cleaning pipeline |
| `data_verify.py` | Post-cleaning validation checks |
| `data_analysis.py` | Revenue, trend, and location analysis |
| `cleaned_sales_data.csv` | Final cleaned dataset used for analysis and the dashboard |
| `Ecommerce_Sales_Trend_Analysis.pdf` | Final written client report |
| `dashboard_screenshot.png` | Power BI dashboard preview |

## Tools Used

Python (pandas) · Power BI · Excel

## Note

This project uses a synthetic dataset built to replicate realistic e-commerce data quality issues (duplicates, missing values, inconsistent formatting, mixed date formats) for portfolio/practice purposes.
