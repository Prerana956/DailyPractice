
from student.student import Student

from student.marks import calculate_grade


s1 = Student("Prerana", 101)

s1.display()


grade = calculate_grade(85)

print("Grade:", grade)
