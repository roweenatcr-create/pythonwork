"""
Smaleest and largest digit in a number
"""
number = int(input("Enter a number:"))#246

largest = 0

smallest = number%10 

while(number!=0): 
    digit = number %10 

    if digit > largest:
       largest = digit
    
    if digit < smallest:
        smallest = digit

    
    number = number//10

print("Largest:",largest)
print("smallest:",smallest)

