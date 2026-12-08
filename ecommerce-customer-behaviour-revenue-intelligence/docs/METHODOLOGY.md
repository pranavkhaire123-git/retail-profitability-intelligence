# Methodology

The source is UCI Online Retail (CC BY 4.0), a historical UK retailer transaction-line dataset.
Revenue is quantity multiplied by unit price in GBP. Orders are distinct invoice numbers.
Cancellation invoices beginning with C and non-positive quantity or unit price are excluded from positive-sales KPIs. Exact duplicate rows and records missing required transaction fields are removed.
Anonymous customer sales remain in the sales fact table but are excluded from customer-level RFM.
RFM recency is measured from one day after the last observed transaction date; frequency is distinct invoices and monetary is summed revenue. Quintile scores are heuristic, not predictive.
No costs, marketing spend, shipping or margin are supplied, so this is revenue analysis, not profit or causal analysis.
