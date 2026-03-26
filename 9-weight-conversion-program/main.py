#Python weight converter

weight = float(input("Enter Your Weight: "))
unit = input("Kilograms OR Pounds (K or L): ")

if unit == "K":
    weight = weight * 2.205
    unit = "Lbs"
    print(f"Your Wright is: {round(weight, 1)} {unit}")
elif unit == "L":
    weight = weight / 2.205
    unit = "Kg"
    print(f"Your Wright is: {round(weight, 1)} {unit}")
else:
    print(f"{unit} was not valid")

# print(f"Your Wright is: {round(weight, 1)} {unit}")