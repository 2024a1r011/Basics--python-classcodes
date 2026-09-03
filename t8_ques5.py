# Take a password and check the length , presence of @, whether first and last characters are different

password = input("Enter the password : ")
length = len(password)

check = password.find("@")
fc= password[0]
lc = password[-1]
print("length of password is : ",length)
print(" @ exists or not : " ,check)
print("if first character is equal to last character :",fc == lc)