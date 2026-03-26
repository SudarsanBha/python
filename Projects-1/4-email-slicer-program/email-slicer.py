email = input("Enter your email: ")

index = email.index("@") # this method return an index number

# then we create two new variable

# username = email[:email.index("@")]
# domain = email[email.index("@") + 1:]
username = email[:index]
domain = email[index + 1:]

print(f"Your username is {username} and domain is {domain}")