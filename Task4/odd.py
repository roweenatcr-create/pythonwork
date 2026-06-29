"""
6. Odd Numbers Counter
   Ask the user for a number and count how many odd numbers exist from 1 to that number.
"""


num = int(input("Enter a number:"))
count = 0
while(num!=0):
    if num%2 != 0:
        count = count +1
    num = num - 1
print("count of odd numbers:",count)