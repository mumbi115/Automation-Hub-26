total = 0
invoices =[1200,650,50,8900,15000,320,6750,25000]
for amount in invoices:
    total = total + amount 

print("Total:",total)
print("Largest:", max(invoices))
print("Smallest:",min(invoices))
print("Number of invoices:", len(invoices))
print("Average:", round (total/len(invoices),2))
limit = 10000
large = 0
for amount in invoices:
    if amount > limit:
        large = large +1
        print("Needs approval:", amount)

print("Large invoices:", large)
invoices.append(999)
print(sorted(invoices, reverse=True))