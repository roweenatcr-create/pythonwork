balance = 10000
while(True):

    amount =int(input("Enter a amount:"))

    if amount>balance:
        print("Insufficient amount")

        break

    balance = balance - amount
    print("Your available amount",balance)