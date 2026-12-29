bill = float(input("Bill amount:"))
tip = float(input("Tip %:"))
while True:
    try:
        people = int(input("Number of people:"))
        if people >= 1:
            break
        print("Please type 1 or more")
    except ValueError:
        print("Please type a whole number")

total = bill + bill * tip / 100
share = total / people

print(f"Each person pays: {share:.2f}")
