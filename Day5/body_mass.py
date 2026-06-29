"""
bmi = weight in kg/(height in meters ^2)

round(bmi , 3) - three decimal point
"""
weight_in_kg = int(input("Enter the weight:"))
height_in_cm = int(input(" Enter the height:"))

height_in_meters = height_in_cm/100
print(height_in_meters)

BMI = weight_in_kg/(height_in_meters**2)

BMI = round(BMI)
print("BMI =",BMI)

"""

if BMI >= 35:
    print("Extremely obese")

elif BMI >=30 and BMI <=34.9 :
    print("Obese")

elif BMI >=25 and BMI <=29.9 :
    print("Overweight")

elif BMI >=18.5 and BMI <=24.9 :
    print("Normal")

else: 
    print("Underweight")



if BMI < 19:
    print("underweight")

elif BMI in range(19,25):
    print("Normal Weight")

elif BMI in range(25,30):
    print("Overweight")

else:
    print("Obese") 
"""

if BMI < 19:
    print("underweight")
elif BMI in range(19,25):
    print("normal weight")
elif BMI in range(25,30):
    print("overweight")
else:
    print("obese")