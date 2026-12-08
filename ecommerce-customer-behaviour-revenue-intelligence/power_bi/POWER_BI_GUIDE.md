# Power BI dashboard guide

1. Run `python run_pipeline.py`.
2. Import `data/processed/sales_lines.csv` and `data/processed/customer_rfm.csv`.
3. Relate customer_rfm[customer_id] (one) to sales_lines[customer_id] (many).
4. Create a Date table and relate it to sales_lines[invoice_date].
5. Add measures from measures.dax.

Recommended pages:
- Executive overview: revenue, orders, AOV, active customers, monthly revenue.
- Product performance: top products by revenue and units.
- Customer intelligence: RFM segment counts, frequency and recency.
- Geography: revenue by country and country slicer.

Use GBP and label the dataset as historical 2010–2011. A native PBIX must be saved from Power BI Desktop; this repository supplies the data model and build guide, not a PBIX file.
