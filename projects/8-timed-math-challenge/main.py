# randomly generate different math questions, ask user those questions, not let them contiune untill they get correct, and then how long it takes for them to answer all the questions.

#step 1: import random
import random

# 8:
import time

#2: then we gonna need operators, caps are because they are constants
OPERATORS = ["+", "-", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 12

# 6: now, determine the total number of problems, set the timer when the user begains
TOTAL_PROBLEMS = 10

# 3: define a function to generate problems that uses one of the operators with min and max operand on the left and the right side.
def generate_problem():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
#4: randomly select a operator, choice(): randomly pick element from a list
    operator = random.choice(OPERATORS)

    expr = str(left) + " " + operator + " " + str(right)
    # print(expr)
    # return expr

# generate_problem()

# 5: now we need to know what answers are
    answer = eval(expr)
    return expr, answer

# expr, answer = generate_problem()
# print(expr, answer)

# 7: 
wrong = 0

# 8: ready to begain? start the timer 
input("Press enter to start!")
print("------------")

start_time = time.time()

# 6: now, determine the total number of problems, set the timer when the user begains
for i in range(TOTAL_PROBLEMS):
    expr, answer = generate_problem()

    # we keep asking them until they get it correct
    while True:
        guess = input("Problem #" + str(i + 1) + ": " + expr + " = ")
        if guess == str(answer):
            break
        wrong += 1 # everytime thry get it wrong it increases

end_time = time.time()
total_time = round(end_time - start_time, 2)

print("--------")
print("Nice Work! You finished in", total_time, "seconds!")

