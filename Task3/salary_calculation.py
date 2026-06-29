"""
9. Write a program to calculate salary with bonus:
   If salary < 20000 → 20% bonus
   20000–50000 → 10% bonus
   >50000 → 5% bonus
"""

salary = int(input("Enter the salary...:"))

if salary <20000:
    bonus = 0.20*salary
    new_salary = salary+ bonus 
elif salary in range(5000,20001):
    bonus = 0.10*salary
    new_salary = salary+ bonus 
elif salary > 5000:
    bonus = 0.05*salary
    new_salary = salary+ bonus 

else: 
    print("invalid")

print("salary after calculation:",new_salary)