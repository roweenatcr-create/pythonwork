"""
11. Password Validator
    Write a function to validate password rules such as minimum length and numbers.
"""

def password(n,num):
    count = 0
    password = input("Enter the password:")
   
    if password.isdigit == True:
        count+=1

    if len(password) > n:

        if count > num:

            print("Password is valid")

    else:

        print("Invalid")
    return password

password(8,3)
