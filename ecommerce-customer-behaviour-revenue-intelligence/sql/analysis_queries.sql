-- SQLite analytics: run after pipeline.py creates retail_intelligence.sqlite
SELECT ROUND(SUM(revenue),2) AS revenue_gbp,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(revenue)*1.0/COUNT(DISTINCT order_id),2) AS aov_gbp
FROM sales_lines;

SELECT year_month, ROUND(SUM(revenue),2) AS revenue_gbp,
       COUNT(DISTINCT order_id) AS orders
FROM sales_lines GROUP BY year_month ORDER BY year_month;

SELECT stock_code, description, ROUND(SUM(revenue),2) AS revenue_gbp,
       SUM(quantity) AS units
FROM sales_lines GROUP BY stock_code, description
ORDER BY revenue_gbp DESC LIMIT 10;

SELECT country, ROUND(SUM(revenue),2) AS revenue_gbp,
       COUNT(DISTINCT order_id) AS orders
FROM sales_lines GROUP BY country ORDER BY revenue_gbp DESC LIMIT 10;

SELECT CASE WHEN frequency=1 THEN 'One-time' ELSE 'Repeat' END AS customer_type,
       COUNT(*) AS customers
FROM customer_rfm GROUP BY customer_type;

SELECT customer_id, frequency, recency_days, ROUND(monetary,2) AS monetary_gbp, segment
FROM customer_rfm ORDER BY monetary DESC LIMIT 20;
