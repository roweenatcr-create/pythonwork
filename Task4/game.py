"""
11. Guess the Number Game
    System sets a number (e.g., 7).
     User keeps guessing until correct. Show number of attempts.
"""
db_num = 7
count = 1
num = int(input("Enter a number:"))
while(num!=db_num):
  num = int(input("Enter a number:"))
  count = count + 1

print("Number of attempts:",count)