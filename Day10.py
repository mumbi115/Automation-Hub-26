from pathlib import Path
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "Invoices"
# Header row
headers = ["Invoice ID", "Category", "Amount", "VAT Rate"]
ws.append(headers)
# Table rows
rows = [
    ["INV-001", "Software", 1200.0, 0.25],
    ["INV-002", "Advisory", 15000.0, 0.25],
    ["INV-003", "Hardware", 25000.0, 0.25],
]
for row in rows:
    ws.append(row)

output_path = Path("invoices_report.xlsx")
wb.save(output_path)
print(f"Saved {len(rows)} rows to {output_path}")