#63Createloginscreenusingcsvfile
import csv
def ValidCred(uname,passw):

    f= open("users.csv","r")
    cr=csv.reader(f)

    for row in cr:
        if row[0]==uname and row[1]==passw:
            print("Welcome",uname,"Access Granted")
            
        else:
             
             print("Invalid userID or Password.")
             return False
             
    
    f.close()
k=1      
if k>0 and k<=3:
    uname=input("Enter the username:")
    passw=input("Enter the password:")
    ValidCred(uname,passw)

    

    while False:
        ValidCred(uname,passw)
        k+=1
        break
    
            


        
    
