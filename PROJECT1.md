# Project 1: Bank export merger

Merges several monthly bank exports into one clean, formatted Excel report.

## What it does
- Reads every CSV in the `exports` folder
- Removes duplicate rows and tidies the text
- Sets aside rows with an invalid date or missing amount
- Categorises transactions with a keyword dictionary
- Writes an Excel report: Summary, Monthly, By category, Transactions, Exceptions

## How to run
1. Put monthly CSV files (date, description, amount) in `exports`
2. Run `pip install pandas openpyxl`
3. Run `python Project1.py`
4. Open `Project1_Report.xlsx`

## Skills used
Python, pandas, openpyxl, functions, dictionaries, file handling

![Report screenshot](project1_screenshot.png)