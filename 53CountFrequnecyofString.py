#53Countthefrequencyofeachletterinastring

txt=input("Enter a string:")
d={}
for ch in txt:
    if ch not in d:
        d[ch]=1 #frequencyaddedagainstcharacterfield
    else:
        d[ch]+=1 #ifcharacteralreadythereincrementby1
  

for k in d:
    print(k,"occurs for", d[k], "times")
