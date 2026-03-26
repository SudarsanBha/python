# step 1: lets declare 3 variables
principle = 0
rate = 0
time = 0

# step 2: 
while True:
    principle = float(input("Enter the principle amount: "))
    if principle < 0:
        print("Principle cant be less than zero")
    else:
        break

# step 3:
while True:
    rate = float(input("Enter the interest rate: "))
    if rate < 0:
        print("rate cant be less than zero")
    else:
        break

# step 4:
while True:
    time = float(input("Enter the time in years: "))
    if time < 0:
        print("Time cant be less than zero")
    else:
        break

total = principle * pow((1 + rate / 100), time)
print(f"Balance after {time} year/s: ${total:.2f}")