"""
11. Ask the user to enter a year.
    Display "Leap year" if divisible by 4, otherwise "Not a leap year".
"""

year = int(input("Enter the year...:"))
if (year%100 == 0 and year%400 == 0) or (year%100 !=0 and year%4 == 0):
    print("Leap year")

else:
    print(" Not a leap year")

"""

if year%100 == 0:
    if year%400 == 0:
       
       print("Leap Year")

else:
    if year%100 != 0:
        if year%4 == 0:
            print("Leap year")

    else:
        print("Not a leap year")
    
"""