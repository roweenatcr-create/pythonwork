expenses = [870,670,780,1200,1300,1400,870]

total = 0
for exp in expenses:
    total = total+exp
print("Total expenses:",total)

average = total/len(expenses)

print(average)
print("========")

print(expenses)

print("Expense greater than avg expense:")
for ex in expenses:
    if ex > average:
        print(ex)


