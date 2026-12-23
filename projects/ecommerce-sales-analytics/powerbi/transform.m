let
    Source = Csv.Document(
        File.Contents("C:\\YOUR\\PATH\\projects\\ecommerce-sales-analytics\\outputs\\cleaned_sales.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers,{
        {"InvoiceNo", type text}, {"StockCode", type text}, {"Description", type text},
        {"Quantity", Int64.Type}, {"InvoiceDate", type datetime}, {"UnitPrice", Currency.Type},
        {"CustomerID", Int64.Type}, {"Country", type text}, {"Revenue", Currency.Type},
        {"YearMonth", type text}, {"Year", Int64.Type}, {"Month", Int64.Type},
        {"DayName", type text}, {"Hour", Int64.Type}
    })
in
    Types
