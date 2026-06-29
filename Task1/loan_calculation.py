"""
**11. Loan Calculation (Basic EMI Approximation)**
Loan amount = ₹50,000
Interest rate = 10% per year
Time = 2 years

Task:

* Calculate total interest
* Calculate total amount to be paid
* Calculate approximate monthly payment
"""

amoun=50000
rate=0.10
Time=2
total_interest=amoun*rate*Time
print("The total interest:",total_interest)
total_amount_paied=amoun+total_interest
print("The total amount paied",total_amount_paied)
emi=total_amount_paied/24
print("The emi:",emi)