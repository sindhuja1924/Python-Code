#42bubblesortcompareadjacentelements

print("#42bubblesort")
a=eval(input("Enter a list of numbers:"))
print("Before sort",a)

n=len(a)
#iterateovereachelement
for i in range(n-1):

#compareeachelementallremainingelement
    for j in range(0,n-1-i):
        if a[j]>a[j+1]:
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp

print("After sort",a)
        
