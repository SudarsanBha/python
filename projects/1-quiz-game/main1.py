print("Welcome To the quiz game!!")

start = input("Would you like to start? ")

if start.lower() != "yes":
    quit()
print("Fantastic!! lets start:")
score = 0

answer = input("What does EPL stands for? ")
if answer.lower() == "english premier league":
    print("Well Done!!")
    score += 1
else:
    print("Please try again..")

answer = input("What does CFC stands for? ")
if answer.lower() == "chelsea football club":
    print("Well Done!!")
    score += 1
else:
    print("Please try again..")

answer = input("What does UCL stands for? ")
if answer.lower() == "uefa champions league":
    print("Well Done!!")
    score += 1
else:
    print("Please try again..")

answer = input("What does WC stands for? ")
if answer.lower() == "world cup":
    print("Well Done!!")
    score += 1
else:
    print("Please try again..")

answer = input("What does NPL stands for? ")
if answer.lower() == "nepal premier league":
    print("Well Done!!")
    score += 1
else:
    print("Please try again..")

print("You scored "+ str(score) + " right questions")
print("You scored "+ str((score / 5) * 100) + "%.")
