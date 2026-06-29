"""
7. Store a correct PIN 1234.
Ask the user to enter PIN.
Display "Access granted" or "Wrong PIN".
"""

db_pin = 1234

pin = input("Enter the PIN...:")

if db_pin == pin:
    print("Access granted")

else:
    print("Wrong pin")
    