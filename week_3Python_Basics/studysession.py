#Name = "Joseph"
# Address = "Nigeria"
# Age = 28

# print(Name)
# print(Address)
# print(Age)

# message = "I have 'cough' now"
# #message = message.1strip()
# print(message)

# intro = f" my name is {Name} i live at {Address} and I am {Age} years old "

# print(intro)

# Full_name = input("What is your full name?")

# # text ="He950llo"
# # num = int(text)
# # print("Retrieved integer is", num)

# age = 45
# print(type(age))
# print(type(str(age)))


# # String slicing
# sentence = "Chris Idakwo is in class session which starts at 9am"
# sentence = "David,Daniel,Sarah,Lola,Iniye,Irine"

# greeting = "Hello, good morning"
# print(len(greeting))

# print(greeting[0:])

print("Hello Python")

#Addition 
# num1 = float(input("Enter the first number for addition: "))
# num2 = float(input("Enter the second number for addition: "))
# sum_result = num1 + num2
# print(f"sum: {num1} + {num2} = {sum_result}")

#Division
# num3 = float(input("Enter the dividend for division: "))
# num4 = float(input("Enter the dividend for division: "))
# div_result = num3 / num4
# print(f"Division: {num3} / {num4} = {div_result}")

#Input two variables

# a = input("Enter the value of the first variable (a): ")
# b = input("Enter the value of the second variable (b) : ")
# # Display the original values
# print(f"Original values: a = {a}, b = {b}")
# #Swap the values using a temporary variable
# temp = a
# a = b
# b = temp

# #Display the swapped values
# print(f"Swapped values: a = {a}, b = {b}")

# #Generate random 
# import random
# print(f"Random number: {random.randint(1, 100)}")

#Convert kilometers to miles

# kilometers = float(input("Enter distance in kilometers: "))
# # Conversion factor: 1 kilometer = 0.621371 miles
# conversion_factor = 0.621371
# miles = kilometers * conversion_factor

# print(f"{kilometers} kilometers is equal to {miles} miles")

# celsius = float(input("Enter temperature in Celsius: "))
# # Conversion formula: Fahrenheit = (Celsius * 9/5) + 32
# fahrenheit = (celsius * 9/5) + 32
# print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit")

# import calendar
# year = int(input("Enter year: "))
# month = int(input("Enter month: "))

# cal = calendar.month(year, month)
# print(cal)

# Function to multiply two matrices

# def add_matrices(mat1, mat2):
#     # Check if the matrices have the same dimensions
#     if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2[0]):
#         return "Matrices must have the same dimensions for addition"
    
#     #Initialize an empty result matrix with the same dimensions
#     result = []
#     for i in range(len(mat1)):
#         row = []
#         for j in range(len(mat1[o])):
#             row.append(mat1[i][j] + mat2[i][j])
#         result.append(row)
#     return result

#Program to sort alphabetically the words from a string

# my_str = input("Enter a string: ")

# # breakdown the string into a list of words
# words = [word.capitalize() for word in my_str.split()]

# # sort the list
# words.sort()
# #display the sorted words

# print("The sorted words are: ")
# for word in words:
#     print(word)

#define punctuation
# punctuations =''()-[]{};:``\,<>./?@#$%^&*_~''
# # To take input from the user
# my_str = input("Enter a string: ")

# #remove punctuation from the string 
# no_punct =""
# for char in my_str:
#     if char not in punctuations:
#         no_punct = no_punct + char
# #Display the unpunctuated string
# print(no_punct)

# def is_disarium(number):
#     #Convert the number to a string to iterate over its digits
#     num_str = str(number)  
    
#     # Calculate the sum of digits raised to their respective positions
#     digit_sum = sum(int(i) ** (index + 1)  for index, i in enumerate(num))
    
#     # Check if the sum is equal to the original number
#     return digit_sum == number

# # Input a number from the user
# try:
#     num = int(input("Enter a number: "))
#     # Check if its a Disarium number
#     if is_disarium(num):
#         print(f"{num} is a Disarium number.")
#     else:
#         print(f"{num} is not a Disarium number.")
# except ValueError:
#     print("Invalid input. Please enter a valid number.")

print("")
print("-------------------------------")
print("")

# Sample List of numbers
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# #Using a list comprehension to filter even numbers
# even_numbers = [num for num in numbers if num % 2 == 0]

# #Print the even numbers
# print("Even numbers in the list: ", even_numbers)

print("")
print("-------------------------------")
print("")
# # Write a Python program to print odd numbers in a list
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# # Using a list comprehension to filter even numbers
# even_numbers = [num for num in numbers if num % 2 != 0]

# # Print the odd numbers
# print ("Odd numbers in the lis:", even_numbers)


# Write a Program that Removes empty List from a List
# Sample List containing Lists
# list_of_lists = [[1, 2, 3], [], [4, 5], [],[6, 7, 8], []]
# #Using a list comprehension to removeempty lists

# filtered_list = [i for i in list_of_lists if i]

# # Print the filtered list
# print("List after removeing empty lists:", filtered_list)

#Write a Python program to Cloning or Copying a list

#1. Using the Slice Operator
# original_List = [1, 2, 3, 4, 7]
# cloned_list = original_List[:]
# print(cloned_list)

#2. Using the List() constructor
# original_List = [1, 2, 3, 4, 5] 
# cloned_list = list(original_List)
# print(cloned_list)

# 3. Using List Comprehension
# original_list = [1, 2, 3, 4, 5]
# cloned_list = [item for item in original_list]
# print(cloned_list)

# Write a Python program to find words which are greater than the given length k
def find_words(words, k):
    # Create an empty List to store words greater than k
    result = []
    
    # Iterate through each word in the List
    for i in words:
        # Check if the length of the i is greater than k
        if  len(i) > k:
            # If yes,append it to the result list
            result.append(i)
    return result

# Example usage
word_list = ["apple", "banana", "cherry", "date", "elderberry", "dragon"]
k = 5
long_words = find_words(word_list, k)
print(f"Words longer than {k} characters: {long_words}")