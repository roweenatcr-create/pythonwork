"""
8. Factorial of a number
"""

number = int(input("Enter the number:"))

fact = 1

for num in range(1,number+1):
    fact = fact*num

print(fact)