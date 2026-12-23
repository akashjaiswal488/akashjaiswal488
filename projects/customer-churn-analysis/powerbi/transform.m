let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(PromotedHeaders,{
        {"customerID", type text}, {"gender", type text}, {"SeniorCitizen", Int64.Type},
        {"Partner", type text}, {"Dependents", type text}, {"tenure", Int64.Type},
        {"PhoneService", type text}, {"MultipleLines", type text}, {"InternetService", type text},
        {"OnlineSecurity", type text}, {"OnlineBackup", type text}, {"DeviceProtection", type text},
        {"TechSupport", type text}, {"StreamingTV", type text}, {"StreamingMovies", type text},
        {"Contract", type text}, {"PaperlessBilling", type text}, {"PaymentMethod", type text},
        {"MonthlyCharges", type number}, {"TotalCharges", type number}, {"Churn", type text}
    }),
    ValidRows = Table.SelectRows(Typed, each [customerID] <> null and [customerID] <> ""),
    UniqueCustomers = Table.Distinct(ValidRows, {"customerID"}),
    AddedTenureBand = Table.AddColumn(UniqueCustomers, "Tenure Band", each
        if [tenure] <= 12 then "01 · 0–12 months"
        else if [tenure] <= 24 then "02 · 13–24 months"
        else if [tenure] <= 48 then "03 · 25–48 months"
        else if [tenure] <= 60 then "04 · 49–60 months"
        else "05 · 61–72 months", type text),
    AddedChurnFlag = Table.AddColumn(AddedTenureBand, "Churn Flag", each
        if [Churn] = "Yes" then 1 else if [Churn] = "No" then 0 else null, Int64.Type)
in
    AddedChurnFlag
