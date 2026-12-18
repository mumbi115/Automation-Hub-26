accounts ={
    "1000":"Bank",
    "1200":"Accounts Receivable",
    "2000":"Accounts Payable",
    "4000":"Sales",
    "5000":"Cost of Goods Sold",
    "6000":"Rent",
    "7000":"Insurance", }
print(accounts["4000"])
print(accounts.get("9999", "Unknown account"))
for code, name in accounts.items():
    print(code, "-", name)
    transactions = [
    ("4000", 12500.00),
    ("6000", -3200.00),
    ("1000", 8000.00),
    ("7000", -450.00),
    
]

total = 0
totals = {}
for code, amount in transactions:
    name = accounts.get(code, "Unknown account")
    print(code, name, amount)
    total = total + amount
    totals[code] = totals.get(code, 0) + amount

print("Net total:", total)
for code, code_total in totals.items():
    print(code, "-", code_total)