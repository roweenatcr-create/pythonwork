"""
Multiple condition 

syntax 

if cond 1:
   stat1
elif cond 2:
   stat2
elif cond 3:
   stat3
   ""
   ""
else: 
    stat9
"""

num = int(input("Enter the number:"))

if num>0:
    print("Number is positive")

elif num<0:
    print("Number is negative")

elif num == 0:
    print("Number is zero")

else:
    print("Number is invalid number")