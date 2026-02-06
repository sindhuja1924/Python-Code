#61Readatextfileanddisplayeachwordseparated

f=open("story.txt","r")

data=f.read()

print("#".join(data))

f.close

f=open("story.txt","r")
data=f.readlines()
print(data)

for line in data:
    for word in line.split():
        print(word,end="#".join(line.split()))

f.close()
