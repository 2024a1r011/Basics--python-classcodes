# print a word in reverse order using  slicing .also check if it is same forward and backward

word = input("Enter a word : ")
res = word[::-1]
print(res)

if word == res:
    print("same")
else:
    print("not same")