"""

12. Login System with Attempt Limit
    User gets only 3 attempts to enter correct username and password. 
    If failed, display "Account Locked"
"""
db_username = "python123"
db_password = "qwerty"

count = 0
"""
while(count<3):
  username = input("Enter the username:")
  password = input("Enter the password:")
  if (db_username == username and db_password == password):
    print("Successful login")
  else:
    print("Invalid username or password")
    count = count + 1 
print("Can't access")

"""

while(True):
    if count == 3:
        break
    username = input("Enter the username:")
    password = input("Enter the password:")
    if (db_username == username and db_password == password):
        print("Sucessful login")
        break
    else:
        print("Try agian")
        count = count+1
