# Step 1: install module pip install cryptography
# step-2 import module: Fernet is a module that allows us to encrypt the password
from cryptography.fernet import Fernet

master_pwd = input("What is the master password? ")

# step-3 :  define key: take a string of text and using a key, turns the string into completly random text. must know the key to see the text.
# we gonna combine key to master_pwd
# define 2 functions, 1 for create a key, 2nd retive a key

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
'''


def view():
    with open("passwords1.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("Username:", user, ", Password:", passw)

def add():
    name = input("Account Name: ")
    pwd = input("password: ")

    with open("passwords1.txt", "a") as f:
        f.write(name + "|" + pwd + "\n")

while True:
    mode = input("add new password or view existing ones (add, view), q for quit? ").lower()
    if mode == "q":
        break

    if mode == "add":
        add()
    elif mode == "view":
        view()
    else:
        print("Invalid Command")
