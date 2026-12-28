import re
from fine import calculate_Fine

#Q1 regular expression
#A student ID must look like BCS2026-045 (BCS, a 4-digit year, a hyphen, 3 digits).
def is_valid_id(student_id):
    pattern = r"BCS\d{4}-\d{3}"
    return re.fullmatch(pattern,student_id.strip()) is not None


#Q4 custom exception(created error)
class BookNotAvailable(Exception):
    pass

#Q3 class
class Book:
    def __init__(self,title,author,copies):
        self.title = title
        self.author = author
        self.__copies = copies

    def issue(self):
        if self.__copies == 0:
            raise BookNotAvailable("no copies left")
        self.__copies -= 1 

    def return_book(self):
        self.__copies += 1

    def get_copies(self):
        return self.__copies

#main pgm
book = Book("python", "R.sharma",2)

try:
    student_id = input("enter student id:")
    if not is_valid_id(student_id):
        raise ValueError("invalid student id")

    days = int(input("enter late days:"))
    fine = calculate_Fine(days)
    book.issue()

except ValueError as e:
    print("input error:",e)

except BookNotAvailable as e:
    print("sorry:",e)

else:
    print("book issued:",book.title)
    print("fine:",fine)
    print("copies left:",book.get_copies())

finally:
    print("thank you for using smartlibray!")