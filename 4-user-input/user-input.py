# Input:  A function that prompts that user to enter data returns the entered data as a string.
input("What is Your name?: ")

# We can set a variable to store user-input.
name = input("What is your name?: ")
age = input("How old are you?: ")


print(f"Hello {name}!")
print(f"You are {age} years olf.")

#Since input() function reurns entered data as a string, when we increment something, we must first convert the result to integer and then can increment.
year = int(input("What year?: "))

# year = int(year)
year += 1

print(f"Your were born in {year} and {age} years old.")