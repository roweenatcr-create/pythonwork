"""
16. Write a program to check shopping delivery:
   Order amount > 2000 → Free delivery
   1000–2000 → Rs.50 delivery
   <1000 → Rs.100 delivery

"""

order_amount = int(input("Enter the order amount:"))

if order_amount >2000:
    print("Free delivery")
elif order_amount in range(1000,2001):
    print("Rs.50 delivery")
else:
    print("Rs.100 delivery")