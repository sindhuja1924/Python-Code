class Triangle:
    def __init__(self,x,y,z):
        self.s1=x#attributes
        self.s2=y
        self.s3=z

    def show(self):
        print("Side 1 is:",self.s1)
        print("Side 2 is:",self.s2)
        print("Side 3 is:",self.s3)

tr= Triangle(7,12,13)#assignsclasstovariable
tr.show()#callclassfunction

tr= Triangle(2,7,4)#assignsclasstovariable
tr.show()
        
        
        
