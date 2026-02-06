#39
print("#39")
A=eval(input("Enter a list of values: "))
print("Before remove",A)
val=0
while val < len(A):
    if A.count(A[val])>1:
        A.remove(A[val])
    else:
        val+=1
#Alwayspointtoindexlikeahuman
print("After remove:", A)
