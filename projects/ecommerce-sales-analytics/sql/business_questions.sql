-- 1. Monthly revenue and order trend
SELECT YearMonth, ROUND(SUM(Revenue),2) AS revenue_gbp,
       COUNT(DISTINCT InvoiceNo) AS orders
FROM sales GROUP BY YearMonth ORDER BY YearMonth;

-- 2. Top countries by revenue (exclude United Kingdom for international view)
SELECT Country, ROUND(SUM(Revenue),2) AS revenue_gbp,
       COUNT(DISTINCT InvoiceNo) AS orders
FROM sales WHERE Country <> 'United Kingdom'
GROUP BY Country ORDER BY revenue_gbp DESC LIMIT 10;

-- 3. Top products by revenue
SELECT StockCode, MAX(Description) AS product,
       ROUND(SUM(Revenue),2) AS revenue_gbp, SUM(Quantity) AS units
FROM sales GROUP BY StockCode ORDER BY revenue_gbp DESC LIMIT 10;

-- 4. Average order value (line-item revenue summed at invoice level)
WITH invoice_totals AS (
  SELECT InvoiceNo, SUM(Revenue) AS order_value FROM sales GROUP BY InvoiceNo
)
SELECT ROUND(AVG(order_value),2) AS average_order_value_gbp,
       ROUND(SUM(order_value),2) AS total_revenue_gbp,
       COUNT(*) AS orders
FROM invoice_totals;

-- 5. Repeat-customer contribution (identified customers only)
WITH customer_orders AS (
  SELECT CustomerID, COUNT(DISTINCT InvoiceNo) AS orders,
         SUM(Revenue) AS revenue
  FROM sales WHERE CustomerID IS NOT NULL GROUP BY CustomerID
)
SELECT CASE WHEN orders > 1 THEN 'Repeat' ELSE 'One-time' END AS customer_type,
       COUNT(*) AS customers, ROUND(SUM(revenue),2) AS revenue_gbp
FROM customer_orders GROUP BY customer_type;

-- 6. Weekday performance
SELECT DayName, ROUND(SUM(Revenue),2) AS revenue_gbp,
       COUNT(DISTINCT InvoiceNo) AS orders
FROM sales GROUP BY DayName ORDER BY revenue_gbp DESC;

-- 7. Revenue by country and month
SELECT Country, YearMonth, ROUND(SUM(Revenue),2) AS revenue_gbp
FROM sales GROUP BY Country, YearMonth ORDER BY Country, YearMonth;
