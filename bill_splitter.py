def ask_number(question, kind, minimum):
    while True:
        try:
            number = kind(input(question))
            if number >= minimum:
                return number
            print(f"Please type {minimum} or more")
        except ValueError:
            print("Please type a valid number")

bill = ask_number("Bill amount:", float, 0)
tip = ask_number("Tip %:", float, 0)
people = ask_number("Number of people:", int, 1)

total = bill + bill * tip / 100
share = total / people

print(f"Each person pays: {share:.2f}")
