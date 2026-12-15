limit = 10000
amount =float(input("Amount excl. VAT: "))
rate=float(input("VAT rate in %(Denmark is 25):" ))
print(amount,rate)
vat= amount* rate/100
total =amount + vat
print("VAT:", round(vat,2))
print("Total:", round(total,2))
if total > limit:
    print("Large invoice: needs approval")
else:
    print("Normal invoice")
