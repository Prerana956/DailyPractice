'''
write python pgm to accept and display details of 2 students using class and object
...using constructor
'''
class Student:
    def __init__(self):
        self.__name=input("enter student name:")
        self.__rno=int(input("enter student rollno:"))
        self.__per=eval(input("enter student percentage:"))

    def display(self):
        print("the student name is",self.__name)
        print("the student rollno is",self.__rno)
        print("the student percentage is",self.__per)

s1=Student()
s2=Student()

s1.display()
s2.display()
    
'''
explanation of program:
The __init__() function is called constructor. The constructor is special
member funciton of class and its name is always __init__().
It is always called when new object of class gets created. 
It is called automatically when object is getting created.

When we define data members for class we generally define them as private.
For private we use 2 underscores before name of the data member
The private members of class cannot be accessed outside class definition.
They can be accessed only inside body of the member function of class
using dot operator on self keyword. the member functions are generally
taken as public
'''