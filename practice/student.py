import datetime
import time
import threading
import grade


# Q1 + Q2 + Q3 + Q4 + Q6 + Q7
class student:
    def __init__(self, roll_no, name, marks=0):
        self.roll_no = roll_no
        self.name = name
        self.set_marks(marks)                        # calls the setter (so the check runs)
        self.admission = datetime.date.today()       # Q7

    # Q3 getter and setter
    def get_marks(self):
        return self._marks

    def set_marks(self, value):
        if value < 0 or value > 100:                 # "or", not "and"
            raise ValueError("Invalid marks")        # Q6
        self._marks = value

    # Q4 + Q8: method that uses the grade module
    def calculate_grade(self):
        return grade.calculate_grade(self.get_marks())

    # Q2
    def display(self):
      print(self.roll_no, self.name, self.get_marks, self.calculate_grade, self.admission)


# Q9: inheritance + override
class MeritStudent(student):
    def calculate_grade(self):
        return grade.calculate_grade(self.get_marks()) + "Merit " 


# Q5: container class
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.students = []

    def add_student(self, s):
        self.students.append(s)

    def display_student(self):
        for s in self.students:
            s.display()


# Q10: report in a thread
def generate_report(h):
    print("Generating report...")
    time.sleep(2)
    for s in h.students:
        print(s.roll_no, s.name, s.get_marks(), s.calculate_grade())
    print("Report ready!")


# ---------- main program ----------
dept = Department("Computer Science")

s1 = student(1, "Aarav", 82)
s2 = MeritStudent(2, "Diya", 88)
dept.add_student(s1)
dept.add_student(s2)

# Q6: invalid marks demo
try:
    s3 = student(3, "Rohan", 150)
    dept.add_student(s3)
except ValueError as e:
    print("Error:", e)

dept.display_student()

t = threading.Thread(target=generate_report, args=(dept,))
t.start()
t.join()