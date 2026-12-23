import pandas as pd
from openpyxl import Workbook

df = pd.read_csv("bank_export.csv")
wb = Workbook()
ws = wb.active
ws.title = "Bank"


ws = wb.create_sheet("Bank") 
df = pd.read_csv("bank_export.csv")
wb = Workbook()
ws = wb.active
ws.title = "Bank"
print("Sheets:", wb.sheetnames)
ws.append(["Date", "Description", "Amount", "Category"])
for row in df.itertuples(index=False):
    ws.append([row.date, row.description, row.amount, row.category])


last = len(df) + 1
ws.append(["", "Total", f"=SUM(C2:C{last})", ""])
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.strftime("%Y-%m")
monthly = df.groupby("month")["amount"].sum()
ws_monthly = wb["Monthly"] if "Monthly" in wb.sheetnames else wb.create_sheet("Monthly")
ws_monthly.delete_rows(1, ws_monthly.max_row)  # avoids duplicate rows on re-runs

monthly_totals = df.groupby("month")["amount"].sum()
monthly_counts = df.groupby("month")["amount"].count()

ws_monthly.append(["Month", "Total", "Transactions"])

for month in monthly_totals.index:
    ws_monthly.append([month, monthly_totals[month], int(monthly_counts[month])])

wb.save("bank_report.xlsx")
print("Saved bank_report.xlsx")