"""
digit square sum of a number

"""

number = int(input("Enter the number:"))

sum = 0

while(number!= 0):

    digit = number%10
   
    square = digit**2
    
    sum = sum + square
    
    number= number//10

print(sum)