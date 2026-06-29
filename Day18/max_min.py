expenses = [870,670,780,1200,1300,1400,870]
costly_exp = expenses[0]

for exp in expenses:

    if exp > costly_exp:
        costly_exp = exp
print("Maximun expenses:",costly_exp)


cheapest_exp = expenses[0]

for exp in expenses:

    if exp < cheapest_exp:
        cheapest_exp = exp

print("Minimum expenses:",cheapest_exp)


