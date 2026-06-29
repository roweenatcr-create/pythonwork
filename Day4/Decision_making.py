"""
Decision making : perform actions based on a conditions

Syntax :
  
if condition:
  stmt 1
  stmt 2
else :
  stmt3
  stmt4
    
"""

number = int(input("Enter the number...:"))

if number % 2 == 0:
    print("even")

else:
    print("odd")