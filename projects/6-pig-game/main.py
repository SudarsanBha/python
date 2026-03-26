# step 1: roll the dice and generate a random number
import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll
'''
value = roll()
print(value)
'''

# how many players they wanna play and continue to ask untill they give the valid number.
# Check if its a valid number
while True:
    players = input("Enter the number of players (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Players must be between 2 - 4")
    else:
        print("Invalid, Try Again.")

# print(players)

# step-2: if they wanna continue to roll yer or no? and start calculating the score.
# 1 - create variables 
max_score = 50
player_scores = [0 for i in range(players)] # a list which contains all of our individual scores. change size based on the players we have. now we are able to store individual scores based on players size.
#print(player_scores)

# 2- lets go through players terms now till someone reach the max_score.
while max(player_scores) < max_score:

# 3- let claclulate the individual player score, in this for loop we simulate single player's entire turn 
    for player_idx in range(players):
        print("\nPlayer number", player_idx + 1, "turn has just started!\n")
        print("Your total score is:", player_scores[player_idx], "\n")
        current_score = 0 # need something to keep track of current score.

# 4- rest of the below must happen untill the player decide to stop the turn,
        while True:
            should_roll = input("Would you like to roll (y): ")
            if should_roll.lower() != "y":
                break
            # If you dont write "y", we gonna break
            # else we gonna roll the dice and store it to a variable. 
            value = roll()
            if value == 1:
                print("You rolled a 1! Turn Done.")
                current_score = 0
                break
            else:
                current_score += value
                print("You rolled a:", value)

            print("Your score is:", current_score)
        
        player_scores[player_idx] += current_score
        print("Your total score is:", player_scores[player_idx])

max_score = max(player_scores)
winning_idx = player_scores.index(max_score)
print("Player number", winning_idx + 1, "is the winner with the score of:", max_score)
# step-3: if stop add that score to total score


# step-4 : if score cross 50, win the game
