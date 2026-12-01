
"""def bank():
    text = input("Greeting: ").strip().lower()
    if text.startswith("hello"):
        print("$0")
    elif text.startswith("h"):
        print("$20")
    else:
        print("$100")

bank()""" # This an alternative method (it use .startswith function)


def bank():
    text = input("Greetings:").strip().lower()

    if text[:5] == "hello":
        print("$0")
    elif text[0] == "h":
        print("$20")
    else:
        print("$100")

bank()