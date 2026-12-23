-- IBM Telco Customer Churn sample | SQLite-compatible analysis
-- Import the source CSV as telco_churn. Keep customerID as an identifier only.

-- 1. Overall churn KPI
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM telco_churn;

-- 2. Churn by contract
SELECT Contract, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM telco_churn GROUP BY Contract ORDER BY churn_rate_pct DESC;

-- 3. Churn by payment method
SELECT PaymentMethod, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM telco_churn GROUP BY PaymentMethod ORDER BY churn_rate_pct DESC;

-- 4. Tenure bands
SELECT CASE WHEN tenure <= 12 THEN '0-12 months'
            WHEN tenure <= 24 THEN '13-24 months'
            WHEN tenure <= 48 THEN '25-48 months'
            ELSE '49+ months' END AS tenure_band,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM telco_churn GROUP BY tenure_band ORDER BY MIN(tenure);

-- 5. Monthly charges by churn status
SELECT Churn, COUNT(*) AS customers,
       ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
       ROUND(AVG(tenure), 1) AS avg_tenure_months
FROM telco_churn GROUP BY Churn;
