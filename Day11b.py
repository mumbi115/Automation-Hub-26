from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = load_workbook("bank_report.xlsx")
ws = wb["Bank"]

header_fill = PatternFill("solid", fgColor="1F4E78")
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")
    for r in range(2, ws.max_row + 1):
        ws.cell(row=r, column=3).number_format = "#,##0.00"
        ws.column_dimensions["A"].width = 12
ws.column_dimensions["B"].width = 28
ws.column_dimensions["C"].width = 14
ws.column_dimensions["D"].width = 14
ws.freeze_panes = "A2"
for r in range(2, ws.max_row):
    cell = ws.cell(row=r, column=3)
    if cell.value < 0:
        cell.font = Font(color="C00000")
    elif cell.value > 5000:
        cell.fill = PatternFill("solid", fgColor="C6EFCE")

for cell in ws[ws.max_row]:
    cell.font = Font(bold=True)
wb.save("bank_report_formatted.xlsx")