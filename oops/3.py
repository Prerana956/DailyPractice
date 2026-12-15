class Person:
    def display(self):
        print("I am a person")


class Student(Person):
    def show(self):
        print("I am a student")


s1 = Student()
s1.display()
s1.show()