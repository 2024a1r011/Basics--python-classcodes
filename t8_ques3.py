# Take an email adress and print username ,domain and reversed domain
email = input("Enter your email : ")
username =email[:email.find("@")]

domain = email[email.find("@")+1:]

reversed_domain = domain[::-1]
print("Username is: ",username)
print("domain is : ",domain)
print("reversed domain is : ",reversed_domain)