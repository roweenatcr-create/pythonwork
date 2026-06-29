"""
item price = 950
quantity = 5
discount = 8% on total price 
delivery price = 47 
find final amount
"""
item_price = 950
quantity = 5
discount_percent = 8
delivery_price = 47
discount_amount = (discount_percent/100)*(item_price*quantity)
print(discount_amount)
total_price = (item_price*quantity)-discount_amount
print(total_price)
Final_price = total_price+delivery_price
print("Final price of the purchase:",Final_price)
