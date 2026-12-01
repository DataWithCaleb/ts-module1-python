def main():
    percentage = get_fraction()
    if percentage<= 1:
        print("E")
    elif percentage>=99:
        print("F")
    else:
        print(f"{percentage}%")


def get_fraction():
    while True:
        try:
            numerator, denominator= input("Fraction:").split("/")
            numerator = int(numerator)
            denominator = int(denominator)
            fraction = round((numerator/denominator) *100)
            if 0<= numerator <= denominator:
                return fraction
            else:
                print("Invalid fraction")
        except (ValueError,ZeroDivisionError):
            print("invalid input")
        

main()