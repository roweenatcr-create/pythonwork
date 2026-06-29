"""
7. Number Reversal
   Take a number from the user and reverse it using a while loop.


"""

num = int(input("Enter a number:"))#567
reverse_digit =0 
digit = 0
while(num!=0):#567
      digit = num%10
      reverse_digit = (reverse_digit*10)+ digit
      num  = num//10
print(reverse_digit)