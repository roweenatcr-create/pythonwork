"""
10. Shopping Cart Total
    User enters item prices continuously. Stop when user types "done". 
    Calculate total bill.
"""

item_price = int(input("Enter the item price:"))
sum = 0
user = input("Shopping done:").lower
while(user != "done" and item_price != 0):
    sum = sum + item_price
    print(sum)
    item_price = int(input("Enter the item price:"))
    user = input("Shopping done:").lower
    
print("Total bill:", sum)