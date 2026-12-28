bill = float(input("Bill amount:"))
tip = float(input("Tip %:"))
people  = int(input("Number of people:"))

total = bill + bill * tip / 100
share = total / people

print(f"Each person pays: {share:.2f}")
