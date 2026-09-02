# Write a prorgam to take an email adress and print the domain name

email =input("Enter email address: ")
domain = email[email.find("@")+1:]
print(domain)