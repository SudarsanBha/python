# ask user to input some kind of time, 5 minutes/ 6 minutes,
# give live countdown time
# when alerm goes off we play a sound

#install playsound
#step-1: import modules
from playsound import playsound
import time

# step-5 
# clear the terminal and make it on the same line, looks like updating the same timeline
# to do this we use t sequence of characters/command/esc-character known as ANSI
# they are invisible character which are used to munipulate the terminal 
# such as: clear/delete something, change the color of something, could make bold/underline/italic/all-kind-of-styles/
# we use 2 of them are:

CLEAR = "\033[2J" # clear the entire terminal screen
CLEAR_AND_RETURN = "\033[H" #return the cursor to the home position, when we print again we gonna print whatever was there before

#step-2 : creating a function, for how much seconds its gonna play
def alerm(seconds):
    time_elapsed = 0 # variable for how much time has elapsed

# step-6 start by clearing the terminal, then print  print(f"{minutes_left:02d}:{seconds_left:02d}"), clear, return to the home position and print again
    print(CLEAR) # still printinhg on a new line

#step-3
    while time_elapsed < seconds:
        time.sleep(1) # wait for 1 second
        time_elapsed += 1

# step-4: now, we wanna figure out how many minutes/seconds are remaining and print that out at screen
        time_left = seconds - time_elapsed
        minutes_left = time_left // 60 #//:integer division gives component of division, 125 // 60 = 2
        seconds_left = time_left % 60 # %: gives reminder after diviison, 125 % 60 = 5

        # print(f"{minutes_left:02d}:{seconds_left:02d}") # :02d - make 2 digits and had it with 0 - formatting 00:00
# STEP-6 continue from above
        print(f"{CLEAR_AND_RETURN}Alerm will sound in: {minutes_left:02d}:{seconds_left:02d}")

# STEP-7 one the alerm is finished with the timer, we want to play the sound
    playsound("alerm.wav")
# step-8 now we need user to determine how many minutes or seconds they want to play the sound
minutes = int(input("How many minutes to wait: "))
seconds = int(input("How many seconds to wait: "))
total_seconds = minutes * 60 + seconds
alerm(total_seconds)




# playsound("alerm.wav")