# E-commerce Customer Behaviour & Revenue Intelligence System

An end-to-end Data Analyst portfolio project using Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite SQL, Excel and Power BI.

## Dataset
UCI Online Retail (CC BY 4.0), a historical transactional dataset.
- Dataset page: https://archive.ics.uci.edu/dataset/352/online+retail
- DOI: https://doi.org/10.24432/C5BW33
- The pipeline downloads the official workbook on first run. Raw data is not committed.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run_pipeline.py
pytest -q
```

The pipeline generates cleaned sales/customer CSVs, a SQLite database, an Excel workbook, charts and `reports/run_metadata.json`.

## Analysis
- Revenue, orders, average order value and units sold
- Monthly revenue trends, top products and countries
- Customer RFM (recency, frequency, monetary) segmentation
- SQL analysis queries in `sql/analysis_queries.sql`
- Power BI DAX and dashboard build instructions in `power_bi/`

## Important limitations
This dataset is historical (2010–2011) and represents one retailer. Revenue is quantity × unit price in GBP; there are no cost, margin, marketing or shipping fields, so this is not profit analysis. Cancellation invoices and non-positive quantity/price rows are excluded from positive-sales KPIs. Anonymous customer sales remain in sales analysis but are excluded from RFM. RFM segments are heuristic.

## Power BI
Import `data/processed/sales_lines.csv` and `data/processed/customer_rfm.csv`, then follow `power_bi/POWER_BI_GUIDE.md`. A native PBIX must be created and saved in Power BI Desktop; this repository includes DAX, theme and model instructions rather than a PBIX.

## Test status
The test suite uses a small deterministic fixture and is not business evidence. The full public dataset pipeline must be run locally to generate actual KPIs and Excel/chart outputs.
