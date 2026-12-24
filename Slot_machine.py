# Python Slot Machine

import random

def spin_row():
    symbols = ['🍒', '🍉', '🍋', '🔔', '⭐']
    
    # results = []
    # for symbol in range(3):
    #     results.append(random.choice(symbols))
        
    # return results
    
    return [random.choice(symbols) for symbol in range(3)]

def print_row(row):
    print("-------------")
    print(" | ".join(row))
    print("-------------")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        match row[0]:
            case '🍒':
                return bet * 2
            case '🍉':
                return bet * 4
            case '🍋':
                return bet * 8
            case '🔔': 
                return bet * 16
            case '⭐':
                return bet * 32 
    
    else:
        return 0

def main():
    balance = 100
    
    print("------------------------")
    print("Welcome to Python Slots")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("------------------------")
    
    while balance > 0:
        print(f"\nCurrent Balance: ${balance}\n")
        
        bet = input("Place your bet amount: ")
        
        if not bet.isdigit():
            print("\nPlease enter a valid amount\n")
            continue
    
        bet = int(bet)
        
        if bet <= 0:
            print("\nBet must be greater than 0\n")
            continue
        
        if bet > balance:
            print("\nInsufficient Balance\n")
            continue
        
        balance -= bet
        
        row = spin_row()
        print("\nSpinning...\n")
        
        print_row(row)
        
        payout = get_payout(row, bet)
        
        if payout > 0:
            print(f"\nYou Won ${payout}")
            balance += payout
        
        else:
            print("\nSorry! you lost this round")

        play_again = input("\nDo you want to spin again (Y/N): ").upper()
        
        if play_again != 'Y':
            break
        
    print()
    print("--------------------------------------------")
    print(f"Game Over! Your final balance is ${balance}")
    print("--------------------------------------------")
    print()
    print("------------------------------------------------------------")
    print('''"Gambling kills dreams, destroys families, and ruins lives"''')
    print('''     "Don't gamble with your future. Built it instead"''')
    print("------------------------------------------------------------")
    
        
if __name__ == '__main__':
    main()