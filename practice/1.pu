
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)

    def calculate_grade(self):
        if self.marks >= 75:
            return "Distinction"
        elif self.marks >= 60:
            return "First Class"
        elif self.marks >= 40:
            return "Pass"
        else:
            return "Fail"


s1 = Student(101, "Prerana", 85)
s1.display()
print("Grade:", s1.calculate_grade())
