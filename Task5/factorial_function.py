"""
13. Factorial Using Function
    Write a function to calculate factorial of a number.
"""

def factorial(number):
    result = 1
    for i in range(1,number+1):
        result = result*i
    return result
print(factorial(5))
print(factorial(6))