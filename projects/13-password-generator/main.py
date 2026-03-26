# allows us to generate a password manager with minumum length
# alllow the user to use the special characters, numbers 

#step-1: import modules
import random
import string # to grab upper/lowercase, all special characters, numbers

# step 2: 
# write a fuction which gonna generate a password
# ask user what the minimum length is, if they want number/ special characters

def generate_password(min_length, numbers=True, special_characters=True): #these are the parameters to pass the functon when we call it, min_length=number, and 2 optional parameters
#     pass

# generate_password(10) # generate 10 char length of password including special characters abd number
# generate_password(10, False) # generate 10 char length of password excluding number but inclufing special characters
# generate_password(10, True, False) # generate 10 char length of password including number but special characters
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    # print(letters, digits, special)
# step 3: now we need to combile all above 3 variables into 1 list or lasrge string where we can choose from and should only contains above parameters
    characters = letters # we are going to have letters no matter what
    if numbers:
        characters += digits # if there is any numbers, they add with charaters
    if special_characters:
        characters += special # if there is any special_characters, they add with charaters

# step-4: now we start a loop and during eery iteration of that loop we gonna generate a new charater untill the length we were asked to create a random password
# lets create variables to store password and chect whether meets criteria
    pwd = ""
    meets_criteria = False # we gonna set the password to true once the password meets the criteria means include numbers and special characters based on input
    has_number = False
    has_special = False

# now while loop: while we are not meeting the criteria or our length of our password is not yet equal or greater than min_length till we gonna adding character to password.
    while not meets_criteria or len(pwd) < min_length:
# now we gonna generate a random character that i wanna add to our password, add it, and if its a number set has number to True, if ahs special character set it to True,  and bottom of the while loop we adjust the meet_criteria variable to tell if the password currently meets the criteriabased on these 2 parameters.
        new_char = random.choice(characters)
        pwd += new_char

        if new_char in digits:
            has_number = True
        elif new_char in special:
            has_special = True

# now update the meets_criteria variable
        meets_criteria = True
        if numbers:
            meets_criteria = has_number
        if special_characters:
            meets_criteria = meets_criteria and has_special

    return pwd
# ask user to give us the information that we pass to the function
min_length = int(input("Enter the minimun length: "))
has_number = input("Do you want to have numbers (y/n)? ").lower() == "y"
has_special = input("Do you want to have special characters (y/n)? ").lower() == "y"
pwd = generate_password(min_length, has_number, has_special)
print("The generated password is:", pwd)

