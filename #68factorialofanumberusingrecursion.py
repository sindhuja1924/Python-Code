num=int(input("Enter num:"))


def Factorial(n):
    if n == 1:
        return 1
    else:
        return n * Factorial(n-1)
    

result=Factorial(num)
print("The factorial is:", result)
