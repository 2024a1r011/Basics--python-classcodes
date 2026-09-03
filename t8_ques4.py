# Take name, branch and year . Generate a code using string concatenation ,slicing and repetition

Name =input("Enter your name : ")
branch = input("Enter your branch : ")
year = input("Enter the year : ")

code = Name[0:3]+branch[0:2]+year[-2:]
print(code)
