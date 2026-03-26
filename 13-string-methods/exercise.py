# Validate User input Exercises.
# 1. username is no more than 12 characters.
# 2. username must not contain spaces.
# 3 username must not contain digits

username = input("Enter a username: ")

#Check if user character is more than 12 characters long
if len(username) > 12:
    print("Your username cant be more than 12 characters")

# Username mustnot contain any spaces: username.find(" ")
elif not username.find(" ") == -1:
    print("Your username can not contain spaces")

# username must not contain digits: username.isalpha()
elif not username.isalpha():
    print("Your username cant contain Numbers")

else:
    print(f"Welcome {username}")

