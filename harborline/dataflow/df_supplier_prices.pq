// df_supplier_prices: Power Query M from section 6.1 (the production SharePoint source).
// Lab 6 builds the same steps over the CSV copy in hl_bronze/Files/reference.
let
    Source   = SharePoint.Files("https://harborline.sharepoint.com/sites/merch", [ApiVersion = 15]),
    File     = Source{[Name = "supplier_prices.xlsx"]}[Content],
    Workbook = Excel.Workbook(File, true),
    Prices   = Workbook{[Item = "Prices", Kind = "Table"]}[Data],
    Typed    = Table.TransformColumnTypes(Prices, {
                   {"product_id", Int64.Type}, {"supplier", type text},
                   {"unit_cost", type number}, {"valid_from", type date}}),
    Valid    = Table.SelectRows(Typed, each [unit_cost] > 0 and [product_id] <> null),
    Trimmed  = Table.TransformColumns(Valid, {{"supplier", Text.Trim, type text}})
in
    Trimmed
