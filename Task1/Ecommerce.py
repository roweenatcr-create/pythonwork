"""
1. E-commerce Order Calculation**
An online store has the following pricing:

* Item price = ₹750
* Quantity = 4
* Discount = 10% on total price
* Delivery charge = ₹50 (only if the total after discount is less than ₹2000)

Task: Calculate the final amount to be paid.
"""


item_Price =750
qty = 4
total_price = item_Price*qty
discount=10
discount_amount=(discount/100)*total_price
delivery_charge=50
final_price = (total_price-discount)
print("The final price is",final_price)
delivery_add=final_price<=2000
print(delivery_add) 