

def main():
    dollar_to_float = float(input("How much does the meal cost? "))
    percent_to_float = float(input("What is the tip percentage? "))

    tip_amount = dollar_to_float * (percent_to_float /100)
    print(f"Leave ${tip_amount:.2f}")

main()