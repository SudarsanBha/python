# Logical Operator: allow us to evaluate multiple conditions (OR, AND, NOT)
# or: at least one condition must be true.
# and: both conditions must be true.
# not: inverts the condition(not False, not True)

# OR Operator: at least one condition must be true.
temp = 25
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The out door Event is cancled")
else:
    print("The outdoor event is still scheduled")

# AND: both conditions must be true.
is_sunny = True

if temp >= 25 and is_sunny:
    print("It is Hot Outside")
    print("It is Sunny")
elif temp <= 0 and is_sunny:
    print("It is cold Outside")
    print("It is Sunny")
elif temp < 28 and temp > 0 and is_sunny:
    print("It is warm outside")
    print("It is Sunny")

# not: inverts the condition(not False, not True)
elif temp >= 25 and not is_sunny:
    print("It is Hot Outside")
    print("It is Cloudy")
elif temp <= 0 and not is_sunny:
    print("It is cold Outside")
    print("It is Cloudy")
elif temp < 28 and temp > 0 and not is_sunny:
    print("It is warm outside")
    print("It is Cloudy")
