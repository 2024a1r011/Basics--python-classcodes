#Write a python prorgam to take a 10-digit mobile number and display only the last 4 digits. Replace the first digits with *****

number =input("Emter mobile number: ")
masked = "******"+number[-4:]
print("Masked mboile number is ",masked)