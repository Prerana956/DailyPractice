import datetime
import threading
import time
import grade


class Student:
    def __init__(self, roll_no, name, marks=0):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks                          # uses setter
        self.admission_date = datetime.date.today() # Q7

    
    def set_marks(self):                                # Q3 getter
        return self._marks

    '''
    The setter is the only door through which a new value enters.
    If bad data (like 150) is going to get in, it will come through here, so this is the best place to stop it.
    '''
    def get_marks(self, value):                         # Q3 setter + Q6 check
        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100")
        self._marks = value
     
    #Read it as: "go to the grade module, use its calculate_grade function, and give it this student's marks."
    def calculate_grade(self):                      # Q4 + Q8
        return grade.calculate_grade(self.marks)

    def display(self):                              # Q2
        print("Roll No        :", self.roll_no)
        print("Name           :", self.name)
        print("Marks          :", self.marks)
        print("Grade          :", self.calculate_grade())
        print("Admission Date :", self.admission_date)
        print("-" * 30)


class MeritStudent(Student):                        # Q9
    def calculate_grade(self):
        bonus_marks = min(self.marks + 5, 100)
        return grade.calculate_grade(bonus_marks)


class Department:                                   # Q5
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_all(self):
        print("Department:", self.dept_name)
        print("=" * 30)
        for s in self.students:
            s.display()


def generate_report(dept):                          # Q10
    print("Generating report...")
    time.sleep(2)
    for s in dept.students:
        print(s.roll_no, s.name, s.marks, s.calculate_grade())
    print("Report ready!")


# ---------- Main program ----------
dept = Department("Computer Science")

s1 = Student(1, "Aarav", 82)
s2 = MeritStudent(2, "Diya", 88)
dept.add_student(s1)
dept.add_student(s2)

# Q6: invalid marks demo
try:
    s3 = Student(3, "Rohan", 150)
    dept.add_student(s3)
except ValueError as e:
    print("Error:", e)

dept.show_all()

t = threading.Thread(target=generate_report, args=(dept,))
t.start()
t.join()