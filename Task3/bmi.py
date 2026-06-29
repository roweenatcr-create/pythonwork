"""
15. Write a program to check BMI category:
   <18.5 → Underweight
   18.5 - 24.9 → Normal
   25 - 29.9 → Overweight
   ≥30 → Obese
"""
weight_in_kg = int(input("Enter the weight:"))
height_in_cm = int(input(" Enter the height:"))

height_in_meters = height_in_cm/100
print(height_in_meters)

BMI = weight_in_kg/(height_in_meters**2)

BMI = round(BMI)
print("BMI =",BMI)

if BMI >=30:
    print("Obese")

elif BMI >=25 and BMI <=29.9 :
    print("Overweight")

elif BMI >=18.5 and BMI <=24.9 :
    print("Normal")

else: 
    print("Underweight")