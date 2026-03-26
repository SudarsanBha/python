import random

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    #ask user to input rock/paper/scissors and q for quit
    user_input = input("Type Rock/Paper/Scissors or Q to quit: ").lower()
    #Check what the user actually typed in
    if user_input == "q":
        break

    #Check user input is more than one thing by creating a list
    if user_input not in options:
        continue
    
    #Generate a random number for rock paper or scissors in the range of 0 to 2
    random_number = random.randint(0, 2)
    #Rock: 0, paper: 1, scissors: 2

    #Assign some variable to rock/paper/scissors to represent computer a choice
    computer_pick = options[random_number]
    print("computer_picked", computer_pick + ".")

    if user_input == "rock" and computer_pick == "scissors":
        print("You won!")
        user_wins += 1
        continue
    
    elif user_input == "paper" and computer_pick == "rock":
        print("You won!")
        user_wins += 1
    # if user_input == "paper" and computer_pick == "rock":
    #     print("You won!")
    #     user_wins += 1
    #     continue
    
    elif user_input == "scissors" and computer_pick == "paper":
        print("You won!")
        user_wins += 1

    else:
        print("You lost")
        computer_wins += 1

print("You won", user_wins, "Times.")
print("Computer won", computer_wins, "Times.")   
print("Goodbye")