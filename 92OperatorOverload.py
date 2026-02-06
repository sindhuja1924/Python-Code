class Point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        return "X is {0} and Y is {1}.".format(self.x,self.y)
    def __add__(self,other):
         x=self.x+other.x #assign result to class variables
         y=self.y+other.y
         return Point(x,y)#newpointafteroperatoroverload
    def __mul__(self,other):
         x=self.x*other.x #assign result to class variables
         y=self.y*other.y
         return Point(x,y)#newpointafteroperatoroverload
    def __mod__(self,other):
         x=self.x%other.x #assign result to class variables
         y=self.y%other.y #another set of values through other
         return Point(x,y)#newpointafteroperatoroverload



p1 = Point(8,11)
p2 = Point(5,9)

print("First point is ", p1)
print("Second point is ",p2)
print("New point after adding is ", p1+p2)
print("New point after multiplying is ", p1*p2)
print("New point of remainders is ", p1%p2)



              
    
