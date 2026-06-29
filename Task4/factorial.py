"""
13. Factorial Calculator
    Ask the user for a number and calculate its factorial using a while loop.
"""

num = int(input("Enter a number:"))

fact = 1

while(num!=0):

    fact = num * fact 
    
    num = num - 1

print(fact)

