bill = float(input("Bill amount:"))
tip = float(input("Tip %:"))
people  = int(input("Number of people:"))
while people < 1:
    print("Please type 1 or more")
    people = int(input("Number of people:"))

total = bill + bill * tip / 100
share = total / people

print(f"Each person pays: {share:.2f}")
