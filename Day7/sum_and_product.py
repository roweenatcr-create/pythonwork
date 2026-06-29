"""
w.a.pr. on the sum of even and product of numbers bwt 10 and 25

"""

total = 0
product = 1

for num in range(10,26):
    if num%2 == 0:
        total = total+num

    else:
        product = product*num

print("even sum",total)
print("odd product",product)