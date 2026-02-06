#43insertionsort
print("43insertionsort")
a = eval(input("Enter the list of numbers:"))

n = len(a)

print("Before sort",a)

for i in range(1,n-1):
    num=a[i]
    j=i-1

#a[1]iscomparedwitha[1-1=0]

    while j>=0 and num<a[j]:

#shiftthegreatervaluetothenextposition
        a[j+1]=a[j]
        
#j=0sofirstindextakesthesmallervalue
        

        a[j]=num #smallervaluecomesonindex0

        #loopbreaks
        j-=1
        

print("After sort",a)

#iterativelythenextvalueiscomparedwiththepreviousone.InsertHighervaluehigherindex

        
