# Take a student full name and roll number . Generate email using first 3letters of ther first name , first three letters of last name , and last three char of roll number

fn = input("Enter first name : ")
ln = input("Enter last name : ")
roll =input("Enter your roll number : ")

email = fn[0:3]+ln[0:3]+roll[-3:]+"@mietjammu.in"
print(email)