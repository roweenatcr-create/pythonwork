"""
7. Write a program to display product of even numbers 
and sum of odd numbers from 10 to 20
"""

product = 1
total = 0

for num in range(10,21):
    if num%2 == 0:
        product = product*num
    else:
        total = total+num
    
print(product)
print(total)