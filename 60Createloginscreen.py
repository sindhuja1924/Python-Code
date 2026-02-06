#60Createloginscreen
passwords={}
def ValidPassword(passw):
    
    

    n=len(passw)

    c=0
    d=0
    s=0
    b=0
    a=0
    if n>=8 and n<=16:
        
        for ch in passw:
            

                if ch.isupper():
                    c+=1

                elif ch.islower():
                    s+=1

                elif ch.isdigit():
                    d+=1
                elif ch in (".;!@#$%^&*()?"):
                    b+=1

                else:
                    a+=1
                    
                
        if a!=0:
            return False
           
        else:
            if c>0 and s>0 and d>0 and b>0:
                 return True

               
            else:
                return False

    else:
         print("Password must have minimum 8 characters and maximum 16 characters.")



    


def create (passwords,u):
    
    for i in range(u):
        userid=input("Enter userid:")
        passw=input("Enter password:")

        if ValidPassword(passw):
            passwords[userid]=passw
            print("You have signed up.")
        else:
            print("Invalid password.")
            

        
        
    

u=int(input("How many users are there:"))

create(passwords,u)

for k in range(3):
    userid= input("Enter the UserId:")
    passw= input("Enter the Password:")

    if passwords[userid]== passw:
        print("Passwords matched!!!!")
        print("Access Granted.")
        break
    else:
        print("Invalid userID or Password.")
else:
    print("Access Denied.")
