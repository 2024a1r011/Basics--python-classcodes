# take a sentence containing double spaces and unwanted spaces at the beginning or end Clean the sentence

sen = input("Enter a sentence :")
new = sen.strip().replace("  "," ")
print(new)