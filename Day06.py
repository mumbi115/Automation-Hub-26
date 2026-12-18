with open("amounts.txt") as f:
    lines = f.readlines()
    amounts = []
for line in lines:
    line = line.strip()
    if line != "":
        amounts.append(float(line))

print(amounts)

total = sum(amounts)
largest = max(amounts)
count = len(amounts)
average = round(total / count, 2)

print("Count:", count)
print("Total:", total)
print("Largest:", largest)
print("Average:", average)
with open("summary.txt", "w") as f:
    f.write("Invoice summary\n")
    f.write("Count: " + str(count) + "\n")
    f.write("Total: " + str(total) + "\n")
    f.write("Largest: " + str(largest) + "\n")
    f.write("Average: " + str(average) + "\n")
print("Summary written to summary.txt")
large_count = 0
with open("large_invoices.txt", "w") as f:
    for amount in amounts:
        if amount > 10000:
            f.write(str(amount) + "\n")
            large_count = large_count + 1

print("Wrote", large_count, "large invoices to large_invoices.txt")