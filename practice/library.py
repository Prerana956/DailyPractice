# Library Management System

# QUESTION 1: 50 MARKS

# Easy (10 Marks)
# Q1. Create Book class with constructor (5): Book ID, Title, Copies
# Q2. Create object and display details (5)

# Moderate (25 Marks)
# Q3. Implement Getter and Setter for Copies (5)
# Q4. Implement issue and return book methods (5)
# Q5. Create Library container class to store multiple books (5)
# Q6. Handle invalid copies using Exception Handling (5)
# Q7. Use datetime module to store issue date (5)

# Difficult (15 Marks)
# Q8. Create fine.py module and import it (5)
# Q9. Implement Book and EBook inheritance and override issue method (5)
# Q10. Create thread for report generation using sleep() and join() (5)
import datetime
import time
import threading
import fine
class book:
    def __init__(self, b_id, title, copies):
        self.b_id = b_id
        self.title = title
        self.set_copies(copies)
        self.issue = datetime.date.today()

    def get_copies(self):
        return self._copies

    def set_copies(self,value):
        if value < 0 :
            raise ValueError("Invalid value")
        self._copies = value 

    def issue_book(self):
        if self.get_copies() == 0:
            print("no copies available!")
        else:
            self.set_copies_copies(self.get_copies - 1)
            print("Book issued:", self.title)    

    def return_book(self):
        self.set_copies_copies(self.get_copies + 1)
        print("Book Returned:", self.title)

    def display(self):
        print(self.b_id, self.title, self.get_copies(), self.issue)

class EBook(book):
    def issue_book(self):                            # e-books never run out
        print("E-Book issued:", self.title)
class library:
    def __init__(self, lab_name):
        self.book=[]

    def add_book(self,b):
        self.book.append(b)

    def display_book(self):
        for i in self.book:
            i.display()    

def report(h):
    print("generating report")
    time.sleep(2)
    for i in h.book:
        print(i.b_id, i.title)


lab = library("IMCC")

b1 = book(1, "python", 3)
b2 = book(2, "java", 5)
b3 = book(3, "js", 8)

lab.add_book(b1)
lab.add_book(b2)
lab.add_book(b3)



try:
    b4 = book(4, "html", -8)
    lab.add_book(b4)
except ValueError as e:
    print("Error:", e)

lab.display_book()


t = threading.Thread(target=report, args=(lab,))        
t.start()
t.join()

   

