# Python Calculator

# variable  to pick an operator
operator = input("Enter an operator (+ - * /): ")

# variable To contain the first number
# When we accept user input they are string data-types- so we must convert them to integer or float to do airthematic calculation.
num1 = float(input("Enter the 1st number: "))

# variable to contain the second number
num2 = float(input("Enter the 2nd number: "))

#print(num1 + num2)

if operator == "+":
    result = num1 + num2
    print(round(result))
elif operator == "-":
    result = num1 - num2
    print(round(result, 1))
elif operator == "*":
    result = num1 * num2
    print(round(result, 2))
elif operator == "/":
    result = num1 / num2
    print(round(result, 3))
else:
    print(f"{operator} is not valid")