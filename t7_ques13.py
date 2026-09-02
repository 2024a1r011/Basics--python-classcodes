# Write a python program to take a string and separate characters present at even index  positions and odd index positions
st = input("Enter a string : ")
even= st[0::2]
odd= st[1::2]
print(f"characters at even index{even},characters at odd index{odd}")