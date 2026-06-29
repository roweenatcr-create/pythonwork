"""
12. Write a program to classify a triangle based on sides:
   All equal → Equilateral
   Two equal → Isosceles
   All different → Scalene
"""

first_side = int(input("Enter the first side:"))
second_side = int(input("Enter the second side:"))
thrid_side = int(input("Enter the third side:"))

if first_side == second_side == thrid_side:
    print("Equilateral Triangle")

elif first_side == second_side or second_side == thrid_side or thrid_side == first_side:
    print("Isoceles Triangle")

else:
    print("Scalene")
    