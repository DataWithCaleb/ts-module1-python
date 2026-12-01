def main():
    amount_due = 50
    while amount_due>0:
        print("Amount Due:", amount_due)
        amount_due -= get_coin()
    print("Change Owed:", -amount_due)


def get_coin():
    try:
        coin = int(input("Insert coin:"))
    except ValueError:
        print("Invalid input, please insert 25,10,or 5 cents.")
        return 0
    if coin in (25,10,5):
        return coin
    print(f"{coin} cent returned. Please insert only 25,10, or 5")
    return 0 

main()

    