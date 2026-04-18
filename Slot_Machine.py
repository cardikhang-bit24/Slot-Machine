import random
def spin():
    symbols = ["🍕", "🍿", "🍩", "🎂", "🌸"]
    return [random.choice(symbols) for x in range(3)]
def print_row(row):
    print("******************")
    print(" ",(row))
    print("******************")
def get_payout(row,bet):
    if row[0]==row[1]==row[2]:
        if row[0] == "🍕":
            return bet*2
        elif row[0]=="🍿":
            return bet*4
        elif row[0]=="🍩":
            return bet*5
        elif row[0]=="🎂":
            return bet*6
        elif row[0]=="🌸":
            return bet*10
    return 0
def main():
    balance = 123
    print("PYTHON SLOT MACHINE")
    print("Symbols: 🍕🍿🍩🎂🌸")
    print(f"Your curent balance amount is ${balance}")
    while balance >0:
        bet = input("Enter your bet amount:")
        if not bet.isdigit():
            print("Please enter a valid number")
            continue
        bet=int(bet)
        if bet>balance:
            print('Insufficient funds')
            continue
        elif bet<=0:
            print("Bet amount must be greater than 0")
            continue
        row = spin()
        print_row(row)
        payout= get_payout(row,bet)
        if payout >0:
            balance += payout
            print(f"You won ${payout}")
        else:
            balance -= bet
            print(f"You have lost. Your balance is ${balance}")
        play_again = input("Do you want to play again? (y/n)").upper()
        if play_again != "Y":
            break
    print(f"Thank you! Your final balance is ${balance}")
if __name__=="__main__":
    main()




