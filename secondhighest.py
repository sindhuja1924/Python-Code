#40secondhighest
print("#40secondhighestnumber")
A=eval(input("Enter a list of values:"))
m=0
for num in A:
    if num > m:
        m = num #mstoresthehighestnumber
res = 0

for num in A:
    if num!= m and num > res: #compareseachvaluewiththehighest
        res = num

print ("Second highest is", res)



        
