class Student:

    def __init__(self):#specifydefaultvaluestopreventerror
        self.rollno = int(input("Enter roll number:"))
        self.name = input("Enter name: ")
        self.marks = int(input("Enter marks: "))

    
    def result(self):
        if self.marks >= 40:
            print(self.name + " is Pass.")
        else:
            print(self.name + " is Fail")

s1 = Student()
print("\n", s1.result())

s2 = Student()
print("\n",s2.result())
    
        
