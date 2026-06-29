"""
6. Simple Interest Calculator
   Create a function to calculate simple interest using principal, rate, and time.
"""

def interest(amount,rate,time):


    interest = (amount*rate*time)/100
    print("Interest:",interest)



interest(1000,8,2)