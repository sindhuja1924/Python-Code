#54ToggleCaseaString

txt=input("Enter a string: ")
result=" "

for ch in txt: 
    if ch.islower():#isisabooleanmethod
        result+= ch.upper() #convertstouppercase
    elif ch.isupper():
        result+= ch.lower()
    else:
        result+= ch

print("Original string:", txt)
print("Resultant string:", result)
    


