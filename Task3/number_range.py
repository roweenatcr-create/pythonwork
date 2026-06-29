"""
20. Write a program to check number range:
    1 -50 → "Low"
    51 - 100 → "Medium"
    >100 → "High"
    Otherwise → "Invalid input"
"""
nummber = int(input("enter the number...:"))

if nummber in range(1,51):
    print("Low")

elif nummber in range(51,101):
    print("Medium")
elif nummber >100:
    print("High")

else:
    print("Invalid")