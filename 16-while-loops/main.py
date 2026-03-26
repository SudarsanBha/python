# While lloops: execute some code while some condition remains true

name = input("Enter Your Name: ")
age = int(input("Enter Your Age: "))

while name == "":
    print("You did not enter your name")
    name = input("Enter Your name: ")

print(f"hello {name}")

while age < 0:
    print(f"Age cant be negative {name}")
    age = int(input("Enter Your age: "))

print(f"You are {age} years old {name}")