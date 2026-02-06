#49
print("#49rotatealistbynposition")
A=eval(input("Enter the list elements:"))
n= int(input("Enter the number of positions to shift:"))

print(A)

for i in range(n):
    temp=A.pop(0)
    A.append(temp)

print(A)
