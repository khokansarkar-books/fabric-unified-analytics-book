EXEC fin.load_fact_sales @days_back = 14;
SELECT COUNT(*) FROM fin.fact_sales;
EXEC fin.load_fact_sales @days_back = 3;
SELECT COUNT(*) FROM fin.fact_sales;
