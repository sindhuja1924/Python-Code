#41selectionsort
print("selectionsort")
a=eval(input("Enter the list of numbers:"))
n=len(a)
print("Before sort:",a)

#iterateovereachelement

for i in range(n-1):
    
#comparewitheveryremeainningelement
    
    for j in range(i+1,n):
        if a[i]>a[j]:
            temp=a[i]
            a[i]=a[j]
            a[j]=temp

print("After sort:",a)
