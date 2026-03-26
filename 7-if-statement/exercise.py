# Must set variable before foing if else statement

# if : Do some code only if some conditions are true.
# else: do something else

age = int(input("Enter Your age: "))

if age >= 100:
    print("You are too old to sign up")
elif age >= 18:
    print("You are now signed up")
elif age < 0:
    print("You are not born yet.")
else:
    print("You must be 18+ to sign up")