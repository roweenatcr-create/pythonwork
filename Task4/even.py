"""
5. Even Numbers
   Print all even numbers from 1 up to a user-given number.

"""

num = int(input("Enter a number"))

while(num>0):
    if num%2 == 0:
        print(num)
    num = num - 1

