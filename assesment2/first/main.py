#Q1 + Q2: Class with constructor, create object, display (10 marks)

class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name   :", self.name)

s1 = Student(1, "Aarav")
s1.display()