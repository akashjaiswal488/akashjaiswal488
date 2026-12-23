// Create a Power Query text parameter named pSalesCsvPath and paste the
// full path to outputs/cleaned_sales.csv into it before refreshing.
let
    Source = Csv.Document(
        File.Contents(pSalesCsvPath),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers,{
        {"InvoiceNo", type text}, {"StockCode", type text}, {"Description", type text},
        {"Quantity", Int64.Type}, {"InvoiceDate", type datetime}, {"UnitPrice", Currency.Type},
        {"CustomerID", Int64.Type}, {"Country", type text}, {"Revenue", Currency.Type},
        {"YearMonth", type text}, {"Year", Int64.Type}, {"Month", Int64.Type},
        {"DayName", type text}, {"Hour", Int64.Type}
    }),
    CleanText = Table.TransformColumns(Types,{
        {"InvoiceNo", each Text.Trim(_), type text},
        {"StockCode", each Text.Trim(_), type text},
        {"Country", each Text.Trim(_), type text}
    })
in
    CleanText
