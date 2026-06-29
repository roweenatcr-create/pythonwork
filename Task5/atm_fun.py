"""
9. ATM Balance Checker
   Write functions for deposit, withdrawal, and balance checking in an ATM system.
"""
def atm(balance):
  while(True):
   
    amount =int(input("Enter a amount:"))

    if amount>balance:
        print("Insufficient amount")

        break

    balance = balance - amount
    print("Your available amount",balance) 

atm(10000)