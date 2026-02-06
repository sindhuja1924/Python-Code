#63LoginScreenUsingcsvfile

def validateUser():
    import csv
uname= input("Enter Username:")
passw= input("Enter Password:")
f=open("users.csv","r")
cr=csv.reader(f)
for row in cr:
    if uname==row[0]and passw ==row[1]:
        print("Welcome",uname,"Access Granted")
        break
    else:
        print("Invalid Username or Password")

    f.close()

    
