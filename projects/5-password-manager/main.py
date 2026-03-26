#step-1 ask user for amster pasword
master_pwd = input("What is the master passsword? ")

# step-6 defining functions
def view():
    #step-8
    with open("passwords.txt", "r") as f:
        #loop through the lines of the file and print it.
        for line in f.readlines(): # readlines(): read the lines in the file

            #step-9: seperating username from the apssword
            data = line.rstrip() # rstrip(): it removes the extra line on the result terminal. 
            user, passw = data.split("|") # split(): take a string, look for the given character and split string into bunch of times it finds the given character and returns a list.
            print("User:", user, ", Password:", passw) 


def add():
    # step-7 inside function....
    #create a new file if the file storing our pw doesnot exist and create the new one storing the password.
    name = input("Account Name: ")
    pwd = input("Password: ")

    #now, open or create a file if it doesnot exist and add this password to it.
    
    # file = open("passwords.txt", "a") as f:
    # file.close()  

    # with: as soon as we are done with operating with the file, will automatically close the file for us. and dont have to manually close it, otherwise somewgere in memory opened file, it will cause problem in the future.
    # "w": overwrite a file if it already exist.
    # "a": add something at the end of the file and create a new file if file doesnot exist.
    # "r": read only.
    # f: name of our file
    # "\n": next line
    with open("passwords.txt", "a") as f:
        f.write(name + "|" + pwd + "\n")

#step -4
while True:
#Step-2 
    mode = input("Would you like to add a new password or view existing ones (view, add), pree q to quit? ").lower()
#step-5
    if mode == "q":
        break

#Step-3
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue