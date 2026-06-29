import random

db_number = random.randint(1,10)
attempt_count = 0

while(True):
    if attempt_count == 3:
        break
    attempt_count = attempt_count+1
    user_input = int(input("Enter a number"))

    if user_input == db_number:
        print*("you have won")
        break
    print("Try again")