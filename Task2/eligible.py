"""
2. Ask the user to enter their age.
   Display "Eligible to vote" if age is 18 or above, otherwise "Not eligible".
"""

age = int(input("Enter the age...:"))

if age >= 18:
    print("Eligible to vote")

else:
    print("Not eligible to vote")