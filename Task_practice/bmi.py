height__cm = int(input("Enter height:"))
weight__kg = int(input("Enter weight:"))

height__mm = height__cm/100
print(height__mm)
bmi = weight__kg/(height__mm**2)
print(bmi)
