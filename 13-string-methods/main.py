# String: Series of characters

name = input("Enter Your Full Name: ")
phone_number = input("Enter Your Phone Number: ")

# len() : Length of a string
#result = len(name)

# variable. : we have acces to various methods

# find() : first accurance of a given character/ position
#result = name.find("B")

# rfind() : to find the last position
#result = name.rfind("a")

#If python doesnot find anything it returns -1

# capatalize() :  to capitalize first letter
#result = name.capitalize()

# upper() : to capatalize all the letters
#result = name.upper()

#lower() : to lowerlize all the letters
#result = name.lower()

# isdigit() : returns true or false if the word contains only digit or not
#result = name.isdigit()

# isdigit() : returns true or false if the word contains only alphabets or not
#result = name.isalpha()

# count() : counts the number of characters within a string
#result = phone_number.count("-")

#replace() : can replllace any character with another
result = phone_number.replace("-", " ")

# To get to know alll the string methods
print(help(str))

print(result)

