#46reversestring
txt=input("Enterthestringtobereversed:")

words = txt.split()
words = words[::-1]
print(words)

rev=""

for w in words:
    
    rev+=w + " "

print(rev)
