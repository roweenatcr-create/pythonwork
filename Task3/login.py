"""
10. Write a program to check login:
   If username and password match → "Login Successful"
   If username correct but password wrong → "Incorrect Password"
   Else → "User not found"
"""
db_username = "Usha@123"
db_password = "helloween"
username = input("Enter the username:")
password = input("Enter the password:")

if db_username == username and db_password == password:
    print("Login successfully")

elif db_username == username and db_password != password:
    print("Incorrect password")

else:
    print("User not incorrect")


