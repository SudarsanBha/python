# Conditional Expression: A one-line shortcut for the if-else statement             (ternanry-operator)
# Print or assign one of two values based on a condition.
# X is condition else Y.

num = 5
a = 6
b = 7
age = 25
tempreature = 30
user_role = "admin"

# Check if the numver is Positive or Negative.
print("Positive" if num > 0 else  " Negative")

# Check if the number is even or odd
result = "Even" if num % 2 == 0 else "Odd"

print(result)

# Maximum Number
max_num = a if a > b else b

print(max_num)

#Minumum Number
min_num = a if a < b else b

print(min_num)

# Adult lor Child
status = "Adult" if age >= 18 else "Child"

print(status)

# Hot or Cold
weather = "Hot" if tempreature > 30 else "Cold"

print(weather)

#
access_level = "Full access" if user_role == "admin" else "Access Denied"

print(access_level)