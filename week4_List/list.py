ages = [23, 30, 46, 94, 13, 24]
print(ages)
print(type(ages))

# Gety the number of items in a list/length of a list
list_length = len(ages)
print("Number of items in the list is:", list_length)

duplicates_scores = [100,30,86,100,92,85,86]
print("\nDuplicate Scores: ", duplicates_scores)

print("\n" +"="*50)
print("LIST FROM USER INPUT")
print("="*50)

student_name = input("Enter student name: ")
student_age = input("Enter student age: ")
student_grade = input("Enter student grade: ")

student_info = [student_name, student_age, student_grade]
print("Student information: ", student_info)