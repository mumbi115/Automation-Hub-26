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
     "refreshments": "Meals",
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
monthly = clean.groupby("month")["amount"].agg(["sum", "count"]).reset_index()
monthly.columns = ["Month", "Net amount", "Transactions"]

by_category = clean.groupby("category")["amount"].sum().reset_index()
by_category.columns = ["Category", "Total"]
by_category = by_category.sort_values("Total")

summary = pd.DataFrame({
    "Item": ["Files read", "Rows read", "Duplicates removed", "Exceptions",
             "Clean rows", "Money in", "Money out", "Net"],
    "Value": [len(files), rows_read, duplicates_removed, len(exceptions),
              len(clean), money_in, money_out, net],
})

transactions = clean[["date", "description", "category", "amount", "month"]].copy()
transactions["date"] = transactions["date"].dt.date
transactions.columns = ["Date", "Description", "Category", "Amount", "Month"]

problems = exceptions[["source_file", "date_text", "description", "amount", "problem"]].copy()
problems.columns = ["File", "Date as written", "Description", "Amount", "Problem"]
with pd.ExcelWriter("Project1_Report.xlsx", engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Summary", index=False)
    monthly.to_excel(writer, sheet_name="Monthly", index=False)
    by_category.to_excel(writer, sheet_name="By category", index=False)
    transactions.to_excel(writer, sheet_name="Transactions", index=False)
    problems.to_excel(writer, sheet_name="Exceptions", index=False)

print("Saved Project1_Report.xlsx")
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

def style_sheet(ws, money_columns=()):
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(horizontal="center")
    for col in ws.columns:
        longest = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(longest + 4, 45)
    ws.freeze_panes = "A2"
    for letter in money_columns:
        for r in range(2, ws.max_row + 1):
            cell = ws[f"{letter}{r}"]
            cell.number_format = "#,##0.00"
            if isinstance(cell.value, (int, float)) and cell.value < 0:
                cell.font = Font(color="C00000")

wb = load_workbook("Project1_Report.xlsx")
style_sheet(wb["Summary"])
style_sheet(wb["Monthly"], money_columns=["B"])
style_sheet(wb["By category"], money_columns=["B"])
style_sheet(wb["Transactions"], money_columns=["D"])
style_sheet(wb["Exceptions"], money_columns=["D"])
wb.save("Project1_Report.xlsx")
print("Styled and saved")