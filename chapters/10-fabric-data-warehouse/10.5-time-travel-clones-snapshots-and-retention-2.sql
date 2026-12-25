-- Freeze the quarter-end state for the auditors
CREATE TABLE fin.fact_sales_2026q3 AS CLONE OF fin.fact_sales
    AT '2026-09-30T23:59:59';
