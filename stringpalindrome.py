#44
print("#44StringPalindrome")

txt=input("Enter a string:")
rev=""

for i in range(len(txt)-1,-1,-1):
    rev+=txt[i]

print("String is", txt)
print("Reverse is", rev)

if txt==rev:
    print("String is a palindrome.")

else:
    print("String is not a palindrome.")
