class Rectangle:
    def __init__(self,l=0,b=0):
        self.l=l
        self.b=b
    def __str__(self):
        return "Length is {0} and Breadth is {1}.".format(self.l,self.b)
    def __gt__(self,other):
         if self.l*other.l>self.b*other.b:
             return True
         else:
             return False
         
    def __eq__(self,other):
         if self.l==other.l and self.b==other.b:
             return True
         else:
             return False
         
         



r1 = Rectangle(4,8)
r2 = Rectangle(6,8)

print("First rectangle: ", r1)
print("Second rectangle: ",r2)

if r1>r2:
    print("First rectangle is bigger in area.")
elif r1==r2:
    print("Recangles are congruent.")
else:
    print("Second rectangle is bigger in area.")
    
    
    
    


