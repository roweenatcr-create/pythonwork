"""
1. Password Retry System
   Ask the user to enter a password. 
   Keep asking until they enter the correct password "python123".
"""


password = input("Enter the password:")


while(password!="python123"):
    password = input("Renter the password")

print("Correct password")
