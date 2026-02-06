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

demp={}
n=int(input("How many employees are there:"))
create(demp,n)
print("Dictionary is", demp)
