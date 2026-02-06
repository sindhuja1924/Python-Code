#69HCFof2numbersusingrecursion
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))

def hcf(n1,n2):
    rem=n1%n2
    if rem==0:
        return n2
    else:
        return hcf(n1,n2)

result=hcf(num1,num2)

print("HCF is :", result)
    
