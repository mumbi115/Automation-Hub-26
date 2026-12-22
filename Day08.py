import pandas as pd

df = pd.read_csv("bank_export.csv")
print(df.head(10))
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
print(df["amount"].sum())
print(df["amount"].max())
print(df["amount"].min())
print(df[["date", "amount"]].head(5))
print(df.tail(3))
print(df["description"])
print("Row count:", len(df))