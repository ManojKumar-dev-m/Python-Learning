def deposit(balance):
    amount = float(input("Enter an Amount to Deposit: "))
    
    if amount <= 0:
        print("-----------------------------")
        print("   Invalid Deposit Amount    ")
        print("-----------------------------")

        return 0
    else:
        return amount
