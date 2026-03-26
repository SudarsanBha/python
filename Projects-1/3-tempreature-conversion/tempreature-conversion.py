unit = input("Is this tempreature is Celcius or Fahrenheit (C/F): ").lower()
temp = float(input("Enter the tempreature: "))

if unit == "c":
    temp = round((9 * temp) / 5 + 32, 1)
    print(f"The tempreature in Fahrenheit is: {temp}°F")
elif unit == "f":
    temp = round((temp - 32) * 5 / 9, 1)
    print(f"The tempreature in Celcius is: {temp}°C")
else:
    print(f"{unit} is an invalid unit of measurement")

