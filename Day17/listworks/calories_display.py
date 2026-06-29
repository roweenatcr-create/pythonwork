calories = [1200,1500,1700,1800,1900,2100,1900,2000]

print(calories)

for cal in calories:
    if cal > 1500:
        print(cal)
print("============")

for cal in calories:
    if cal<1600:
        print(cal)
print("============")

for i in range(1,8):
    print(calories[i])
print("=============")

total = 0

for cal in calories:
    total= total+ cal
print(total)
print("============")
sum = 0

for cal in calories:
    sum = sum + cal
average = (sum/len(calories))

print(average)
