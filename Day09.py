import pandas as pd 
df = pd.read_csv("bank_export.csv")
print(df.shape)
big_in = df[df["amount"] > 5000]
print(big_in)
print("Money in over 5000:", big_in["amount"].sum())
big_out = df[df["amount"] < -5000]
print(big_out)
print("Money out over 5000:", big_out["amount"].sum())
sales_over_10k = df[(df["category"] == "Sales") & (df["amount"] > 10000)]
print(sales_over_10k)
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.to_period("M")

print(df.groupby("month")["amount"].sum())
money_in = df[df["amount"] > 0].groupby("month")["amount"].sum()
money_out = df[df["amount"] < 0].groupby("month")["amount"].sum()

print("Money in:")
print(money_in)
print("Money out:")
print(money_out)
biggest_by_category = df.groupby("category")["amount"].min()
print(biggest_by_category)
df["month"] = pd.to_datetime(df["date"]).dt.to_period("M")
monthly_totals = df.groupby("month")["amount"].sum().sort_values()
print(monthly_totals)