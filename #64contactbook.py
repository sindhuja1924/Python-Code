import os
import pickle

def addContact():
    name=input("Enter name:")
    phone = input("Enter phone no:")
    #openslistinbinaryappendmode
    pickle.dump(data,f)
    f.close()
    print("Added Successfully.")

def display():
    f=open("contacts.dat","ab")
    print("-"*30)
    print("Name\t\tContact")
    
    try:
            
        while True:
            
            data=pickle.load(f)
            print(data[0]+"\t|\t"+data[1])
            

            

    except:
        f.close()
        #whenlistenditwillclosefile

def search():
    name=input("Enter name to be searched:")
    f=open("contacts.dat","rb")
    g=open("temp.dat","wb")
    print("-"*30)

    n=0
    print("Name\t\tContact")

    try:
        while True:
            data=pickle.load(f) #loadfileandstoreinvariable.Itallocatesmemoryforthefileinthegivendatastructurewhichcanbereferencedusingthevariablename.
            if data[0]==name:
                print(data[0]+"\t\t"+data[1])
                n+=1 #incrementcounter
    except:
        f.close()
        

        if n==0:
            print("No such contact found.")
    

def update():
    name=input("Enter name to be updated:")
    f=open("contacts.dat","rb")
    g=open("temp.dat","wb")
    print("-"*30)

    n=0
    print("Name\t\tContact")

    try:
        while True:
            data=pickle.load(f) #loadfileandstoreinvariable.Itallocatesmemoryforthefileinthegivendatastructurewhichcanbereferencedusingthevariablename.
            if data[0]==name:
                print(data[0]+"\t\t"+data[1])#existingdetails
                phone=input("Enter the modified phone number:")
                name=input("Enter the modified name:")
                data[1]=phone #newnumber
                data[0]=name
                n+=1 #incrementcounter
                pickle.dump(data,g)#storenewvaluesintemplist
    except:
        f.close()
        g.close()

        if n==0:
            print("No such contact found.")#itmeansthepreviousloopconditionwasn'tsatisfied
        else:
            os.remove("contacts.dat") #removeobsoletefile
            os.rename("temp.dat","contacts.dat")#renameupdatedtemp

    
    
    
def delete():
    name=input("Enter name to be deleted:")
    f=open("contacts.dat","rb")
    g=open("temp.dat","wb")
    print("-"*30)

    n=0
    print("Name\t\tContact")

    try:
        while True:
            data=pickle.load(f) #loadfileandstoreinvariable.Itallocatesmemoryforthefileinthegivendatastructurewhichcanbereferencedusingthevariablename.
            if data[0]==name:
                print("Deleted Record: "+data[0]+"\t\t"+data[1])#existingdetails
                del data[1]
                del data[0]
                n+=1 #incrementcounter
                pickle.dump(data,g)#storenewvaluesintemplist
    except:
        f.close()
        g.close()

        if n==0:
            print("No such contact found.")#itmeansthepreviousloopconditionwasn'tsatisfied
        else:
            os.remove("contacts.dat") #removeobsoletefile
            os.rename("temp.dat","contacts.dat")#renameupdatedtemp


    

while True:
    print("-"*30)
    print("Press 1-Add a new contact.")
    print("Press 2-Display all contacts.")
    print("Press 3-Search a contact.")
    print("Press 4-Update a contact.")
    print("Press 5-Delete a contact.")
    print("Press any other number to EXIT.")
    print("-"*30)

    choice= int(input("Enter a choice:"))

    if choice ==1:
        addContact()
    elif choice == 2:
        display()
    elif choice == 4:
        update()
    elif choice == 3:
        search()
    elif choice == 5:
        delete()
    else:
         break

        
    
    
   
    
