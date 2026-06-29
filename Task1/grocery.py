"""
**6. Grocery Store Billing**
A customer buys:

* Rice: 5 kg at ₹60/kg
* Sugar: 2 kg at ₹45/kg
* Oil: 1.5 liters at ₹150/liter

A discount of ₹100 is applied if the total exceeds ₹500.

Task: Calculate the final bill.
"""

rice_qty=5
rice_price=60
sugar_qty=2
sugar_price=45
oil_qty=1.5
oil_price=150
total_price=(rice_qty*rice_price)+(oil_price*oil_qty)+(sugar_price*sugar_qty)
print("The total price is",total_price)
discount=100
total_price_after_discount=total_price>=500
print("The total price after discount",total_price_after_discount)
add_discount=total_price-discount
print("The discount added",add_discount)