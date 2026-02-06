num = int(input("Enter a number: "))
sq = num ** 2
print("Square is",sq)

if str(sq).endswith(str(num)):
    print("Automorphic Number")

else:
    print("Not an Automorphic Number")

a=int(input("Enter the upper limit:"))
print("Automorphic numbers are:\n")
for num in range (1,a+1):
    sq = num ** 2
    n = len(str(num))
    end = sq % 10 ** n

    if end == num:
        print(num)
