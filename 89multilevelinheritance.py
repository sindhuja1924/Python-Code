class Person():
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name is", self.name)
        print("Age is", self.age)

class Student(Person):

    def __init__(self, name, age, dob):
        self.dob=dob
        super().__init__(name,age)
        #Person.__init__(name,age)

    def displayInfo(self):
        #self.display()
        #super().display()
        Student.display(self)
        print("Date of birth is", self.dob)

class Intern(Student):
    def __init__(self,name,age,dob,stipend):
        self.stipend= stipend
        super().__init__(name,age,dob)
    def displayData(self):

        self.displayInfo()
        #super().displayInfo()
        Student.displayInfo(self)
        
        
        print("Stipend is ",self.stipend)
        

p = Intern("S", 32, "13-03-2000",10000)

p.displayData()

        
