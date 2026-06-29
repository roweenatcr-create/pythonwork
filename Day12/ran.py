import random

db_number = random.randint(1,10)

while(True):

    user = int(input("Enter a number:"))
    if user == db_number:
        print("Yeah... won")
        break
    print("Try again...")