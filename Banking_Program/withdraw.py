def withdraw(balance):
    amount = float(input("Enter an Amount to Withdraw: "))
    
    if amount <= 0:
        print("-----------------------------")
        print("Amount must be Greater than 0")
        print("-----------------------------")
        
        return 0
    elif amount > balance:
        print("-----------------------------")
        print("    Insufficient Balance     ")
        print("-----------------------------")

        
        return 0
    else:
        return amount