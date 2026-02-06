A=eval(input("Enter a list of numbers:"))
num=int(input("Enter a number to be searched:"))

for i in range(len(A)):
    if A[i]== num:
        print("Found at:", i+1)
        
else:
    print("Not found")
    
