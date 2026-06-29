"""
8. ATM Withdrawal System User has a balance of 10000.
 Allow withdrawals until balance becomes zero or user exits. 
 Display remaining balance after each transaction.


"""
db_amount = 10000

while(10000!=0):
    amount_withdrawel = int(input("Enter the widrawel:"))
    balance = db_amount - amount_withdrawel
    print("Balance",balance)
    db_amount = balance
    if balance == 0:
        break