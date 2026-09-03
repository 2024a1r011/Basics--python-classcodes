# take a roll number like 2024a1r011 and extract admission year,program code,and roll number digits using slicing

email = input("Enter your email : ")

admission_year=email[0:4]
print(admission_year)
program_code=email[4:7]
print(program_code)
roll_number_digits=email[7:]
print(roll_number_digits)