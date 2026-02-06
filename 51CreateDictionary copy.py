#51createadictionary
#Dictionaryconsistsofkeyvaluepair

def create(demp,n):
    for i in range(n):
        ename = input("Enter employee name:")
        sal = int(input("Enter the salary:"))
        currency=(input("Enter currency:"))
        job=(input("Enter job:"))
        demp[ename]=sal

        #demp.update({ename:sal})

def search(demp,name):
    if name in demp:
        demp[name]+= demp[name]*25/100
        print("Salary Updated!!!")

    else:
        print("No employee found with given name.")

demp={}#allocatesmemory
n=int(input("How many employees are there:"))
create(demp,n)#createsdatastructure

print("Dictionary is", demp)

name=input("Enter Employee name whose salary has to be increased:")

search(demp,name)
print("Dictionary is:", demp)
