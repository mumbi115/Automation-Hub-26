import glob
import pandas as pd

files = sorted(glob.glob("exports/*.csv"))
print("Files found:", files)

frames = []
for path in files:
    part = pd.read_csv(path)
    part["source_file"] = path
    frames.append(part)

raw = pd.concat(frames, ignore_index=True)
rows_read = len(raw)
print("Rows read:", rows_read)
raw["description"] = raw["description"].str.strip()
raw = raw.drop_duplicates(subset=["date", "description", "amount"])
duplicates_removed = rows_read - len(raw)
print("Duplicates removed:", duplicates_removed)
raw["date_text"] = raw["date"]
raw["date"] = pd.to_datetime(raw["date"], errors="coerce")
raw["amount"] = pd.to_numeric(raw["amount"], errors="coerce")

bad = raw["date"].isna() | raw["amount"].isna()
exceptions = raw[bad].copy()
clean = raw[~bad].copy()

exceptions["problem"] = ""
exceptions.loc[exceptions["amount"].isna(), "problem"] = "Missing amount"
exceptions.loc[exceptions["date"].isna(), "problem"] = "Invalid date"

print("Clean rows:", len(clean))
print("Exceptions:", len(exceptions))
print(exceptions[["source_file", "date_text", "description", "amount", "problem"]])
rules = {
    "rent": "Rent",
    "client": "Sales",
    "software": "Software",
    "salary": "Payroll",
    "supplies": "Supplies",
    "insurance": "Insurance",
    "telephone": "Utilities",
}

def categorise(description):
    text = description.lower()
    for keyword, category in rules.items():
        if keyword in text:
            return category
    return "Uncategorised"

clean["category"] = clean["description"].apply(categorise)
clean["month"] = clean["date"].dt.strftime("%Y-%m")
clean = clean.sort_values("date")

print(clean["category"].value_counts())
money_in = round(clean[clean["amount"] > 0]["amount"].sum(), 2)
money_out = round(clean[clean["amount"] < 0]["amount"].sum(), 2)
net = round(clean["amount"].sum(), 2)

print("Money in:", money_in)
print("Money out:", money_out)
print("Net:", net)