'''
write python pgm to accept and display details of 2 students using class and object
'''
class Student:
    def accept(self):
        self.name=input("enter student name:")
        self.rno=int(input("enter student rollno:"))
        self.per=eval(input("enter student percentage:"))

    def display(self):
        print("the student name is",self.name)
        print("the student rollno is",self.rno)
        print("the student percentage is",self.per)

s1=Student()
s2=Student()

s1.accept()
s1.display()

s2.accept()
s2.display()
    