# Retail Profitability & Revenue Intelligence System

An end-to-end retail analytics project using Python and Microsoft Excel, supported by PostgreSQL SQL, automated tests and a business insights report.

## Business problem
Retail sales growth can hide inconsistent profitability. The project examines product profitability, discounts, regional margins, customer behaviour, time patterns and order-to-ship efficiency.

## Verified dataset
- **9,994** line items · **5,009** distinct orders · **793** customers · **1,862** products
- Sales **$2,297,200.86** · Profit **$286,397.02** · Margin **12.47%**
- Period **2014-01-03 – 2017-12-30** · Negative-profit rows retained: **1,871**

## Stack
Python, Pandas, NumPy, Matplotlib, OpenPyXL, Jupyter, pytest, PostgreSQL and Excel.

## Architecture
```mermaid
flowchart TD
 A[Superstore CSV] --> B[Validation and Cleaning]
 B --> C[Feature Engineering]
 C --> D[EDA and Advanced Analysis]
 D --> E[Processed Data and KPIs]
 E --> F[Excel Dashboard]
 E --> G[PostgreSQL SQL]
 D --> H[Business Insights]
 B --> I[Automated Tests]
```

## Project structure
`data/` raw and processed data · `notebooks/` four analysis notebooks · `src/` reusable modules · `excel/` workbook and guide · `sql/` schema and analysis queries · `reports/` insights and QA · `charts/` actual generated charts · `tests/` automated tests.

## Actual findings
- Highest-profit category: **Technology** ($145,454.95).
- Strongest subcategory: **Copiers** ($55,617.82); weakest: **Tables** ($-17,725.48).
- Strongest regional margin: **West (14.94%)**; weakest: **Central (7.92%)**.
- Discount/profit line-item correlation: **-0.219**; this is not causal evidence.

Full question → analysis → finding → interpretation → recommendation: [`reports/Retail_Business_Insights.md`](reports/Retail_Business_Insights.md).

### Analysis chart previews
These are generated from the uploaded data (not screenshots of the Excel application):
- ![Monthly sales and profit](charts/monthly_sales_profit.png)
- ![Profit by region](charts/profit_by_region.png)
- ![Profit by subcategory](charts/profit_by_subcategory.png)
- ![Discount versus profit](charts/discount_vs_profit.png)
- ![Sales by customer segment](charts/segment_sales.png)

## Excel workbook
Open [`excel/Retail_Profitability_Intelligence.xlsx`](excel/Retail_Profitability_Intelligence.xlsx). It has all ten requested sheets, formula-driven KPI cards and date/region/category selectors, native editable charts, Excel Tables, conditional formatting and formula examples. It has pivot-ready summaries but **no prebuilt PivotTables, slicers or PivotCharts**; see [`excel/EXCEL_GUIDE.md`](excel/EXCEL_GUIDE.md) for exact creation steps.

## Run locally
Python 3.10+:
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/run_pipeline.py
pytest -q
```
Dataset source: [Kaggle Sample Superstore](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Raw dataset is excluded from Git by default; place the downloaded CSV at `data/raw/sample_superstore.csv`.

## SQL
Run `sql/schema.sql`, load the processed CSV, then run `sales_analysis.sql`, `profitability_analysis.sql` and `customer_analysis.sql`. Distinct orders use `COUNT(DISTINCT order_id)` to avoid line-item double counting.

## Limitations
No cost, inventory, CAC, return-reason, marketing-spend or delivery timestamp fields. RFM is dataset-relative, discount correlation is not causation, and shipping days measure order-to-ship only.

## Author
**pranavkhaire123** · [GitHub: pranavkhaire123](https://github.com/pranavkhaire123)
