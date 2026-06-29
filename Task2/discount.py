"""
10. Ask the user to enter bill amount.

"""

amount = int(input("Enter the amount:"))

if amount >= 1000:
    print("Discount applied")
else:
    print("No discount")