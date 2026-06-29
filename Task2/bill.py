"""
9. Ask the user to enter bill amount.
If amount is 1000 or more, display "Discount applied", else "No discount".
"""

db_amount = 1000

amount = int(input("Enter the amount...:"))

if db_amount >= amount:
    print("Discount applied")

else:
    print("No discount")
