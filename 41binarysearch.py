A=eval(input("Enter a list of numbers:"))
num= int(input("Enter a number to be searched:"))

beg=0
end=len(A)-1
while beg <= end:
    
    mid = (beg+end)//2
    if A[mid]==num:
        print("Found at:", mid+1)
        break
    elif A[mid]<num:
        beg=mid+1
    elif A[mid]>num:
        end=mid-1
        
else:
    print("Not found.")
