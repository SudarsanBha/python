# Typecasting: The process os converting a variable from one data type to another   str(), int(), float(), bool()

name = "Sudarsan Bhandari"
age = 31
gpa = 4.1
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

#Changing  data types
gpa = int(gpa)
print(gpa)

age = float(age)
print(age)

gpa = str(gpa)
print(gpa)
gpa += "1"
print(gpa)

name = bool(name)
print(name)