"""
4. Ask the user to enter a password.
   Display "Valid password" if its length is at least 8 characters, otherwise "Too short".
"""

password = input("Enter the password...:")

if len(password) >= 8:
    print("Valid password")

else:
    print("Too short")
