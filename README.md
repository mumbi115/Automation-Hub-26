# Automation Hub 26

A daily log of my hands-on practice in Python automation, built alongside my move from finance into ERP systems analysis.

## Goal
Use scripting to automate repetitive finance and ERP tasks: data cleaning, reconciliations, reporting and system integrations.

## Skills I'm building
- Python
- SQL
- APIs

## Structure
- `Day01.py`: first script
- `Day02.py` : VAT calculator with an approval limit (variables, input, if/else)
- `Day03.py`:Invoice totals with lists and loops
- `Day04.py`:Functions — reusable VAT calculator (`calculate_vat`), large-invoice check (`is_large`), and list totaler (`total_of_list`)
- `Day05.py`:Dictionaries. Script: map account codes to account names and look them up.
- `Day06.py`:Read and write text files. Script: read amounts from a .txt file and write a summary file.
- `Day08.py`:Install pandas. Load a CSV bank export and print the first 10 rows.
- `Day09.py`:Filter and sum with pandas: all payments above 1,000, totals by month.
- `Day10.py`: Excel export with `openpyxl` — create a new `.xlsx` workbook with a header row and invoice table
- `Day11.py`: Multi-sheet Excel reporting with `openpyxl` — build a `Bank` sheet with a dynamic `SUM` total row and a `Monthly` summary sheet with totals and transaction counts (`.count()`), plus safe re-run handling
- `Day11b.py`:Format that Excel file: bold headers, number formats, column widths.
- `Day12.py` : reconcile a ledger and a bank export (outer merge, unmatched rows, amount differences)
- `Day13.py` (Project 1): Multi-file export merger — discover and load multiple CSV/Excel exports with `pathlib` and `pandas`, normalize schemas/dates, deduplicate records, and write a clean consolidated `.xlsx` report with summary sheets
- `Day14.py`Project1.py` : merges several bank exports into one cleaned, formatted Excel report
- New scripts are added as I learn, one per practice day


## Progress log
- Day 01: set up Git and GitHub, wrote my first script
- Day 02: built a VAT calculator that flags invoices over a limit
- Day 03: wrote a script to total invoice amounts  and find the largest invoice 
- Day 04: Functions — built `calculate_vat`, `is_large`, and `total_of_list` in `Day04.py`, tested edge cases and `sum()` match,
- Day 5: Dictionaries — mapped account codes to names, handled unknown codes with `.get()`, computed net and per-account totals (`totals`),
- Day 6:Reading and writing files — built `Day06.py` to read 7 invoices from `amounts.txt` (Total: `57620.5`, Largest: `25000.0`, Average: `8231.5`), write `summary.txt`, and export amounts over `10000` (`15000.0`, `25000.0`) to `large_invoices.txt`,
- Day 8: Pandas CSV basics — installed `pandas`, loaded a bank export CSV with `pd.read_csv()`, printed the first 10 rows with `df.head(10)`, and verified row count.
- Day 09: filtered a bank export by amount and category, and calculated monthly totals with pandas
- Day 10: Excel export basics — installed `openpyxl`, created `Day10.py`, and wrote a header row + invoice table to `invoices_report.xlsx`.
-Day 11: Multi-sheet Excel reports & troubleshooting — wrote `Day11.py` to export `bank_report.xlsx` with a `Bank` sheet (including a `=SUM(...)` total) and a `Monthly` sheet (total and transaction count per month), resolving file-lock `PermissionError`s, sheet-variable ordering, and syntax/indentation issues.
-Day 11b: formatted the report with styles, widths and highlights
- Day 12: built a mini reconciliation that lists unmatched items and amount differencesgit add .
- Day 13: (Project 1): Merged multiple financial exports into one Excel report — built `Day13.py` to ingest several source files with `pandas`/`pathlib`, standardize column names and date formats, remove duplicates, and export a consolidated workbook with totals and breakdown sheets.For Project 1 on Day 13, I brought together everything from Weeks 1–2 into a single pipeline: instead of manually opening separate CSV or Excel exports, Day13.py locates the source files with pathlib, standardizes headers and dates, drops duplicate rows, and outputs one reconciled Excel workbook with summary totals. It turns scattered raw exports into an auditable handoff file."
- Day 14:finished Project 1, a formatted Excel report with an exceptions sheet


