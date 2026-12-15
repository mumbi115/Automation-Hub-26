def calculate_vat(amount, rate=25):
    vat = amount * rate / 100
    total = amount + vat
    return vat, total
vat, total = calculate_vat(1000)
print("VAT:", vat)
print("Total:", total)
vat, total = calculate_vat(1000, 10)
print("VAT at 10%:", vat)
def is_large(total, limit=10000):
    return total >limit
invoices =[1250,450,50,8900,15000,320,6750]

for amount in invoices:
    vat,total = calculate_vat(amount)
    if is_large(total):
        print(amount, "-> total", round(total, 2), "needs approval")
    else:
        print(amount, "-> total", round(total, 2))
        vat, total = calculate_vat(0)
    print("VAT on 0:", vat)
    vat, total = calculate_vat(100,0)
    print("VAT at 0%:", vat)
    def total_of_list(amounts):
        total = 0
        for amount in invoices:
            total = total + amount
        return total

    stretch_total = total_of_list(invoices)
    builtin_total = sum(invoices)

    print("Stretch total:", stretch_total)
    print("Built-in sum:", builtin_total)
    print("Matches sum()?", stretch_total == builtin_total)