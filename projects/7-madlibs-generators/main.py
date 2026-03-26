# have some story
# Story will have replacable words
# inject them in the story
# print the result

# Step-1: open the story file
with open("story.txt", "r", encoding="utf-8") as f:
    story = f.read()
#print(story)


# step-2: look for all of the words in the story.
# find every words inside <>, take that words, and store in store kind of list or set we gonna have access to.

# words = [] # if we are to remove dupllcates use set
words = set()
start_of_word = -1

target_start = "<"
target_end = ">"

# loop through the story:
for i, char in enumerate(story): 
# enumerate: gives us access to the position and the element at that position
# we gonna check if i is eqoal to <>
    if char == target_start:
        start_of_word = i

    if char == target_end and start_of_word != 1:
        word = story[start_of_word: i + 1]

        # words.append(word) # if we are to remove duplicate use add()
        words.add(word)
        start_of_word = -1 #now we find one of the word an we start finding next word.

# print(words)

# step-4: ask the user to give words to replace with, go and replace al the words by setting up a dictionary
answers = {}

# loop through all the unique words we have, and ask the user to give values for it.
for word in words:
    answer = input("Enter a word " + word + ": ")
    answers[word] = answer
    #this wil now create a dictionary that has all the words associates with the value.

# print(answers)

# now we have values and answers, we can take every single instance of thiese words and repace

for word in words:
    story = story.replace(word, answers[word])

print(story)

