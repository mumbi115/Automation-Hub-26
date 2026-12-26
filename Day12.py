import pandas as pd

ledger = pd.read_csv("ledger.csv")
bank = pd.read_csv("bank.csv")

print(ledger.shape, bank.shape)
merged = ledger.merge(
    bank,
    on="reference",
    how="outer",
    suffixes=("_ledger", "_bank"),
    indicator=True,
)

print(merged["_merge"].value_counts())
ledger_only = merged[merged["_merge"] == "left_only"]
bank_only = merged[merged["_merge"] == "right_only"]

print("In ledger only:")
print(ledger_only[["reference", "description_ledger", "amount_ledger"]])

print("In bank only:")
print(bank_only[["reference", "description_bank", "amount_bank"]])
both = merged[merged["_merge"] == "both"].copy()
both["difference"] = (both["amount_ledger"] - both["amount_bank"]).round(2)
differences = both[both["difference"] != 0]

print("Amount differences:")
print(differences[["reference", "amount_ledger", "amount_bank", "difference"]])
print("Matched:", len(both) - len(differences))
print("Amount differences:", len(differences))
print("Ledger only:", len(ledger_only))
print("Bank only:", len(bank_only))

print("Ledger total:", ledger["amount"].sum())
print("Bank total:", bank["amount"].sum())