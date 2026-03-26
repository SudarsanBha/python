unit = input("Is this tempreature in Celsious or Fahrenheit (C/F): ")
temp = float(input("Enter the temperature: "))
1
if unit == "C":
    print(f"The tempreature in fahrenheit is: {temp}F")
    temp = round((9 * temp) / 5 + 32, 1)
elif unit == "F":
    temp = round((temp - 32) * 5 / 9, 1)
    print(f"The tempreature in celsius is: {temp}C")
else:
    print(f"{unit} is an invalid unit of measurement")