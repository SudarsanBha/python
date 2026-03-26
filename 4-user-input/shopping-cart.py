# Cretate a shopping cart program. need 3 variables

item = input("what item would you like to buy?: ")
price = float(input("What is the price?: "))
quantity = int(input("How many would you like?: "))

total = price * quantity

print(f"you have brought {quantity} x {item}/s")
print(f"Your total is: ${total}")

#This is how to accept user input in python.