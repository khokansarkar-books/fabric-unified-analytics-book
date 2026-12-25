COPY INTO fin.stg_supplier_prices
FROM 'https://onelake.dfs.fabric.microsoft.com/Harborline-Dev/hl_bronze.Lakehouse/Files/reference/supplier_prices.csv'
WITH (FILE_TYPE = 'CSV', FIRSTROW = 2);
