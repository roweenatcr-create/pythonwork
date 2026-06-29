"""
6. Store a correct username "admin". Ask user to enter username and check if it matches.Display "Welcome" or "Invalid user".

"""

bd_username = "admin"

username = input("Enter the username...:")

if bd_username == username:
    print("Welcome")
else:
    print("Invalid username")
