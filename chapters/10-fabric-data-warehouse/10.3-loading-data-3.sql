SELECT TOP 10 *
FROM OPENROWSET(
    BULK 'https://onelake.dfs.fabric.microsoft.com/Harborline-Dev/hl_bronze.Lakehouse/Files/reference/supplier_prices.csv',
    FORMAT = 'CSV', HEADER_ROW = TRUE
) AS prices;
