print("Welcome to my computer quiz")

playing = input("Do you wnat to play? ")

# text = "TIM Is Great!"
# print(text.lower())

if playing.lower() != "yes":
    quit()

print("Okay! lets play: ")
score = 0

answer = input("What does CPU stand for? ")
#answer = input("What does CPU stand for? ").lower()


if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!!")

answer = input("What does GPU stands for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1

else:
    print("Incorrect!!")


answer = input("What does RAM stands for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!!")


answer = input("What does PSU stand for? ")
if answer.lower() == "power supplying unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!!")


print("You got " + str(score) + " questions correce!")
print("You got " + str((score / 4) * 100) + "%.")