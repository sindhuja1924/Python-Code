class Employee():
    def __init__(self,eid,name,salary):
        self.eid = eid
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Id is", self.eid)
        print("Name is", self.name)
        print("Salary is", self.salary)

class Worker(Employee):

    def __init__(self, eid, name, salary, overtime_hrs):
        self.overtime_hrs = overtime_hrs
        super().__init__(eid,name,salary)
        #Person.__init__(name,age)

    def displayInfo(self):

        #self.display()
        #Student.display(self)

        super().display()
        print("Overtime Hours Worked", self.overtime_hrs)
        print("Overtime earned is ", self.overtime_hrs*50)

class Salesman(Employee):
    def __init__(self,eid, name,salary, sales):
        self.sales = sales
        super().__init__(eid, name, salary)
        
    def displayInfo(self):

        #self.display()
        super().display()
        #Student.display(self)
        
        
        print("Monthly sales ",self.sales)
        print("Commission earned is", self.sales*0.1)
        

p = Worker(32, "S",100000,5)
p.displayInfo()

s=Salesman(32,"S",100000,400)
s.displayInfo()

        
