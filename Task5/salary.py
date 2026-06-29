"""
15. Employee Salary Calculator
    Write a function to calculate employee salary including bonus and deductions.
"""
def salary(amount):
    final_amount = 0

    if amount in range(0,10001):

        final_amount = amount+3000
    elif amount in range (10001,25000):

        final_amount = amount+5000

    else:
        final_amount = amount+7500
    print("Salary with bonus:",final_amount)

salary(15000)



