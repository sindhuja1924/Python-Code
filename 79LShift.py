#shiftlistbynumber
def LShift(Arr,n):
    for i in range(n):
        val=Arr.pop(0)
        Arr.append(val)

    print(Arr)

A=[10,20,30,40,17,15,16]
LShift(A,9)

