# TO Calculate Compound Interest
# A = p(1 + r / n)^t
# A = Amount, P = Principle, r = Rate of Interest, t = time, n = Percentage

principle = 0
interest = 0
time = 0

while True:
    principle = float(input("Enter the Principle Amount: "))
    if principle < 0:
        print("Principle must not be less than 0")
    else:
        break

while True:
    interest = float(input("Enter the Rate of Interest: "))
    if interest < 0:
        print("Interest must not be less than 0")
    else:
        break

while True:
    time = float(input("Enter the time in Years: "))
    if time < 0:
        print("Time must not be less than 0")
    else:
        break

amount = principle * pow((1 + interest / 100), time)
print(f"The Amount after {time} years is ${round(amount, 2):,}")