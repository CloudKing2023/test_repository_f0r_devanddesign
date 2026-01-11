# secret_number = 6
# guess_attempt = 3
# guess_count = 0

# while guess_count < guess_attempt:
#     guess = int(input("Enter a number: "))
#     guess_count +=1
#     if guess == secret_number:
#         print("Correct")
#         break
#     else:
#         print("You have lost")
        
    
# write a program that takes a number
# the number should be the end of your range
# use a for loop to print every even number within the range
# and print the total number of even numbers withn that range

print("Even numbers between 1 to 10")
number = int(input("Enter a number: "))
index = 1
while index < 10:
    if index % 2 == 0:
        print(index, end=" ")
    index += 1        