#59ValidPassword

def ValidPassword():
    
    password=input("Enter the required password:")

    n=len(password)

    c=0
    d=0
    s=0
    b=0
    a=0
    if n>=8 and n<=16:
        
        for ch in password:
            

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
                    break
                
        if a!=0:
            print("Password is not valid.")
           
        else:
            if c>0 and s>0 and d>0 and b>0:
                 print("Password is strong.")

               
            else:
                print("Password strength is weak.")

    else:
         print("Password must have minimum 8 characters and maximum 16 characters.")


ValidPassword()
    
    
        
            
