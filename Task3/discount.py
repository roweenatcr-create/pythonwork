"""
11. Write a program to calculate discount:
   Purchase amount:
   <1000 → 5%
   1000–5000 → 10%
   >5000 → 15%
"""
amount = int(input("Enter the purchase amount"))


if amount <1000:
    discount = amount*(5/100)
    print(discount)
elif amount in range(1000,5001):
    discount= amount*(10/100)
    print(discount)
else:
    discount = amount*(15/100)
    print(discount)