"""
Is this a prime number

"""
number = int(input("Enter the number:"))
"""
is_prime = True

for i in range(2,number):
    if number%i == 0:
        is_prime = False
        break # to exist from loop

print(is_prime)
"""

num = int(input("Enter a number:"))
is_prime = True

for i in range(2,num):
    if num%i ==0:
        is_prime = False
        break
print(is_prime)
