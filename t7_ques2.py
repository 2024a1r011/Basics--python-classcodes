# Write a python program to take a student name and roll number , then generate a username using the first three letters of the name and last 2 digits of the roll number
name = input("Enter a username :")
roll = input("Enter the roll number :")

user_name = name[0:3]+roll[-2:]
print(user_name)