#47MinusandComplementofTwosets
a = eval(input("Enter a list:"))
b = eval(input("Enter a list:"))

M=a.copy()
U=a.copy()
C=[]

for val in b:
    if val in a:
        M.remove(val)
    elif val not in a:
        U.append(val)
        C.append(val)
    

print(a)
print(b)
print(U)
print(M)
print(C)
