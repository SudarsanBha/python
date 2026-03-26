 # step 1- import tie module
import time

# step 2- ask the user how long they like to set the timer for
# create a variable
my_time = int(input("Enter the time in seconds: "))

# step 3- now we need to create a loop. we could use either while or for loop
# for x in range(0, my_time): # to count forward
for x in range(my_time, 0, -1): # to count backward
    seconds = x % 60 # to display digitall clock, need to calculate how many minutes, seconds, hours are there
    minutes = int(x / 60) % 60 # %60 because we would not like to cross 60
    hours = int(x / 3600) # % 24 if we had days

    # print(x) # to display each step
    # print(f"00:00:{seconds}")
    # print(f"00:00:{seconds:02}") # :02 to add two digits all the time
    # print(x) # to display each step
    
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1) # sleep() : to sleep for givem amout of time

print("Time's up")
