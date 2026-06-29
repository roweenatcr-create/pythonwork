"""
Smallest digit in a number
"""


number =  int (input("Enter a number:"))#456

smallest = number %10

while(number!=0):
    digit = number%10
    if digit < smallest:  
        smallest = digit 

    number = number //10

print("Smallest number",smallest)
