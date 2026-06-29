db_user_name = "django@123"
db_password_name = "password@123"

user_name = input("Enter the username...")
password = input("Enter the password...")

if db_user_name == user_name and db_password_name == password:
    print("Access granted")

else:
    print("Access denied")
    