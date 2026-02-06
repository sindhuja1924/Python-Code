#63LoginScreenUsingcsvfile

def validateUser(n,p):
    import csv
    
    f=open("users.csv","r")
    cr=csv.reader(f)
    for row in cr:
        if n==row[0]and  p==row[1]:
            return True
            break
        else:
            return False

        f.close()

        
