"""
12. Shopping Cart Total
    Create a function that accepts item prices and returns total bill amount.
"""
def total_bill(item):
    sum = 0
    while(True):
      item_price = int(input("Enter the item price:"))
      
      sum = sum + item_price
      if item_price == 0:
        break   

  
    print("total_bill:",sum)


total_bill(3)