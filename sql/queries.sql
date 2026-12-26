-- 1. Top 5 Funds by AUM
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV Per Month
SELECT
strftime('%Y-%m', date) AS month,
AVG(nav) AS avg_nav
FROM nav_history
GROUP BY month
ORDER BY month;

-- 3. SIP Year-wise Growth
SELECT
strftime('%Y', month) AS year,
SUM(sip_inflow_crore) AS total_sip
FROM monthly_sip_inflows
GROUP BY year;

-- 4. Transactions by State
SELECT
state,
COUNT(*) AS transactions
FROM investor_transactions
GROUP BY state
ORDER BY transactions DESC;

-- 5. Expense Ratio below 1%
SELECT
scheme_name,
expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1;

-- 6. Top 10 Funds by 5-Year Return
SELECT
scheme_name,
return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;

-- 7. Average Sharpe Ratio
SELECT AVG(sharpe_ratio)
FROM scheme_performance;

-- 8. Risk Grade Distribution
SELECT
risk_grade,
COUNT(*)
FROM scheme_performance
GROUP BY risk_grade;

-- 9. Average Expense Ratio by Category
SELECT
category,
AVG(expense_ratio_pct)
FROM scheme_performance
GROUP BY category;

-- 10. Total Transactions by Payment Mode
SELECT
payment_mode,
COUNT(*)
FROM investor_transactions
GROUP BY payment_mode;