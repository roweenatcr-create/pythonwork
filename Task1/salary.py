"""
**2. Salary Breakdown**
An employee has:

* Basic salary = ₹25,000
* HRA = 20% of basic
* Bonus = ₹5,000
* Tax = 10% on total salary (basic + HRA + bonus)

Task: Find the final in-hand salary.

"""
basic_salary=25000
hra=20
hra_amount=(20/100)*basic_salary
bonus=5000
total_salary=basic_salary+hra_amount+bonus
tax=10
tax_amount=(tax/100)*total_salary
final_inhand_salary=total_salary-tax_amount
print("The final in hand salary is",final_inhand_salary)
