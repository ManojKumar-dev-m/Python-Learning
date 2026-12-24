# Python Banking Program

from show_balance import show_balance
from withdraw import withdraw
from deposit import deposit

def main():
    balance = 0
    is_running = True

    while is_running:
        print("\n************************")
        print(f"    Banking Program")
        print("************************")
        print("1.Show Balance")
        print("2.Withdraw")
        print("3.Deposit")
        print("4.Exit\n")
        
        choice = int(input("Enter Your Choice (1-4): "))
        print()
        
        match choice:
            case 1:
                show_balance(balance)
            case 2:
                balance -= withdraw(balance)
                show_balance(balance)
            case 3:
                balance += deposit(balance)
                show_balance(balance)
            case 4:
                is_running = False
            case _:
                print("\nInvalid Choice ! Enter Valid one")

    print("\nThank You! Have a Nice Day ✨")
    
if __name__ == '__main__':
    main()