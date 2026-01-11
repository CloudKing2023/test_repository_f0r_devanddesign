state = "Kaduna"


print(state)
print(type(state))

print("")
print("---------------------------------------------")
print("")

#Length of a string
print("******String Length******")
print("")
print("The length of the string 'Kaduna' is:", len(state))

country = "Nigeria"
print("")
print("----------------------")
print("")

#Transform to Lower
print ("**********Lowercase********")
print("")
print("Nigeria".lower())
print("")
print("----------------------")
print("")

# Transform to upper case 
print("********8 Uppercase *********")
print("")
print("Nigeria".upper())

print("")
print("----------------------")
print("")

# Transform to Title case
event_name = "Uefa champion league"
print("******** Title case *********")
print("")
print(event_name.title())

age = "9999"
print("Is -99999 numeric", age.isnumeric())

age = 45
print(age)
print(type(str(age)))

# text = "He8950llo"
# num = float(text)
# print(num)

# names = None
# print(bool(names))

# #String slicing
# sentence = "Chris Idakwo is in a class that starts at 9pm"

print("")
print("----------------------")
print("")
students = "David,Daniel,Sarah,lola,Idiya"

greeting = "Hello, good morning"

print(len(greeting))

#---------Index position by computing
# -1 less
print(greeting[:])

print("")
print("----------------------")
print("")

# ---> Format: string[start:end:step]
print(greeting[1:4:2])

# Reversing a string using a negative step

print("")
print("----------------------")
print("")
print(greeting[::-1])


print("******** Strip ********")

username = " __+chris.idakwo@email.com "
print("Username", username)
print("Username:", username.lstrip(" __+"))


print("")
print("----------------------")
print("")

# ------String concatenation ------
first_name = "John"
last_name ="Doe"
score = 80
full_name = first_name + " " + last_name
print("full_name:" , full_name)

# John Doe scored 80 out of 100

sentence = first_name + " " + last_name + " scored " + str(score) + " out of 100"
print(sentence)

# String Formatting
print("******** String Formatting ********")
# F-String
sentence_f = f" {first_name} {last_name} scored {score} out of 100"
print(sentence_f)

sentence_fa = "{fname} {lname} scored {sc} out of 100".format(fname =first_name, lname=last_name, sc=score)
