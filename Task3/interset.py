"""
18. Write a program to calculate bank interest:
    Age < 18 → 4%
    18–60 → 6%
    >60 → 8%
"""

amount = int(input("Enter the amount:"))
age = int(input("Enter the age:"))


if age<18:
    rate = 4
    interset = (amount*rate)/100
    print(interset)
elif age in range(18,61):
    rate = 6
    interset = (amount*rate)/100
    print(interset)
else:
    rate = 8
    interset = (amount*rate)/100
    print(interset)