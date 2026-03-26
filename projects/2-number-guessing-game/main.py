#step 1: import random module
import random

# random.randrange(start, stop)
#upto
# r = random.randrange(-1, 11)
#Included
# r1 = random.randint(11)
# print(r)
# print(r1)

#step 3: ask user to type a range of number
top_of_range = input("Type a range number: ")

# step 4: make sure typed-in is a number, and greater than 0
if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please type a number next time.")
    quit()

#step 2: we are generating a random number from 0 upto inclufing 11.
random_number = random.randint(0, top_of_range)
#print(random_number)

#step 7: how many times user makes a guess
# everytime we see "guesses", they are after 6th step.
# create a variable and set it to 0
guesses = 0

#step 5: we wanna keep asking the user to type in a guess for the number untill they get it correct.
# while all other above conditions are true, 
while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please type a number next time.")
        continue
        # what continue does is to take us back to the top of the loop.
    
#step 6: if user typed-in correct
    if user_guess == random_number:
        print("You got it!")
        break
    # else:
        # print("You got it wrong!")
# step 8: tell the user if the guess is greater or less than the random number.
    elif user_guess > random_number:
        print("You were above the number!")
    else:
        print("You were below the number!")

#step 6: if user typed-in correct
#     if user_guess == random_number:
#         print("You got it!")
#         break
#     else:
#         # print("You got it wrong!")
#step 8: tell the user if the guess is greater or less than the random number.
#         if user_guess > random_number:
#             print("You were above the number!")
#         else:
#             print("You were below the number!")
    

print("You got it right in", guesses, "guesses.")

