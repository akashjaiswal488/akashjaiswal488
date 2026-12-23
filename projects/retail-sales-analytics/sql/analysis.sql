-- Retail Sales Analytics | SQLite / PostgreSQL-compatible core SQL
-- Revenue is net of line-level discounts; currency: INR.

CREATE TABLE IF NOT EXISTS retail_orders (
  order_id TEXT PRIMARY KEY,
  order_date DATE NOT NULL,
  region TEXT NOT NULL,
  city TEXT NOT NULL,
  customer_id TEXT NOT NULL,
  segment TEXT NOT NULL,
  category TEXT NOT NULL,
  product TEXT NOT NULL,
  quantity INTEGER NOT NULL CHECK (quantity > 0),
  unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
  discount_pct NUMERIC(5,4) NOT NULL CHECK (discount_pct BETWEEN 0 AND 1),
  payment_method TEXT NOT NULL
);

-- 1. Executive KPIs
SELECT COUNT(DISTINCT order_id) AS orders,
       COUNT(DISTINCT customer_id) AS customers,
       SUM(quantity) AS units_sold,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct)) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM retail_orders;

-- 2. Monthly revenue trend
SELECT strftime('%Y-%m', order_date) AS order_month,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales
FROM retail_orders GROUP BY 1 ORDER BY 1;

-- 3. Regional and category contribution
SELECT region, category,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales
FROM retail_orders GROUP BY region, category ORDER BY net_sales DESC;

-- 4. Customer repeat-purchase analysis
WITH customer_orders AS (
  SELECT customer_id, COUNT(DISTINCT order_id) AS order_count,
         SUM(quantity * unit_price * (1 - discount_pct)) AS lifetime_sales
  FROM retail_orders GROUP BY customer_id
)
SELECT CASE WHEN order_count > 1 THEN 'Repeat' ELSE 'One-time' END AS customer_type,
       COUNT(*) AS customers, ROUND(SUM(lifetime_sales), 2) AS net_sales
FROM customer_orders GROUP BY 1;

-- 5. Discount effectiveness by category
SELECT category, ROUND(AVG(discount_pct) * 100, 2) AS avg_discount_pct,
       ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2) AS net_sales,
       SUM(quantity) AS units_sold
FROM retail_orders GROUP BY category ORDER BY net_sales DESC;
