# write a python prorgam to take a password and check whether it contains @ and has atleast 8 characters
password =input("Enter the password :")
new = "@" in password and len(password)>=8
print(new)