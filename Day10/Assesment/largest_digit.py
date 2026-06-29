"""
display largest digit in a number

"""

number = int(input("Enter a number:"))
num = 0
while(number!=0):
    digit = number%10
    print(digit)
    
    if digit> num:
        num = digit
    
    number = number//10

print("Largest number :",num)
     
