"""
**8. Electricity Bill Calculation**
Electricity usage:

* First 100 units → ₹5/unit
* Next 100 units → ₹7/unit
* Remaining units → ₹10/unit

User consumed 250 units.

Task: Calculate total bill.
"""

first_set=100
second_set=100
remaining_set=250-first_set-second_set
first_set_price=5
second_set_price=7
remaining_set_price=10
total_bill=(first_set*first_set_price)+(second_set*second_set_price)+(remaining_set*remaining_set_price)
print("The total bill:",total_bill)