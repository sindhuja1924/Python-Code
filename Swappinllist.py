A= eval(input("Enter a list of numbers:"))
print("Before swap:", A)

for i in range(0,len(A),2):
    if i<=(len(A)-1):
        temp=A[i]
        A[i]=A[i+1]
        A[i+1]=A[i]
        break
    

print("After swap:",A)
