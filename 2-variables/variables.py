# A resuable container for a value (data-types: string, integre, float, boolean)
# A variable behaves as if it was the vale it contains.
# Each variable should have a unique name.
# To assign variable we use assignment operator =
# We could use variable along with ssme text using f string. f-format

# String: "Series of character"
first_name = "Sudarsan"
food = "Pizza"
email = "sudarsan_bh2@yahoo.com" 

print(first_name)
print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is: {email}")

# Integer: Whole Numbers.
age = 30
quantity = 3
num_of_students = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students")

# Floats: Is a number contsins a decimal number. floating number
price = 10.99
gpa = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"Your gpa is: {gpa}")
print(f"You ran {distance}km")

# Booleans: True or False
# First letter is capital
is_student = True
for_sale = False
is_online = True

print(f"Are you a Student?: {is_student}")

if is_student:
    print("You are a Student")
else:
    print("You are not a student")


if for_sale:
    print("That item is for sale")
else:
    print("That item is Not Available")


if is_online:
    print("You are Online")
else:
    print("You are offline")

# Exercise: Post a variable ceach for each above mentioned data-types
user_name = "Sid_bh2"
year = 2026
pi = 3.14
is_admin = True

print(f"Name: {user_name} in {year} discovered the value of {pi} and is {is_admin}")