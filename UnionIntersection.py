#47Union&IntersectionofTwoLists
a = eval(input("Enter a list:"))
b = eval(input("Enter a list:"))

U=a.copy()
I=[]

for val in b:
    if val in a:
        I.append(val)
    else:
        U.append(val)

print(a)
print(b)
print(U)
print(I)
