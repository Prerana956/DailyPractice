
import libraryutils


# Q1: Book Class
class Book:

    def __init__(self, id, name, author):
        self.id = id
        self.name = name
        self.author = author
        self.available = True


# Q2: Member Class
class Member:

    def __init__(self, name):
        self.id = libraryutils.generate_id()
        self.name = name

    def display(self):
        print("Member ID:", self.id)
        print("Member Name:", self.name)


# Q8: Inheritance
class StudentMember(Member):
    pass


class FacultyMember(Member):
    pass


# Q4: Library Class
class Library:

    total_books = 0

    def __init__(self):
        self.books = []

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        Library.total_books += 1
        print("Book added successfully!")

    # Display Books
    def display_books(self):

        for book in self.books:
            print(book.id, book.name, book.author)

    # Issue Book
    def issue_book(self, id):

        for book in self.books:

            if book.id == id:

                if book.available:
                    book.available = False
                    print("Book issued successfully!")
                    return

                else:
                    raise Exception("Book already issued!")

        raise Exception("Book not found!")

    # Return Book
    def return_book(self, id):

        for book in self.books:

            if book.id == id:
                book.available = True
                print("Book returned successfully!")
                return

        print("Book not found!")

    # Q10: Class Method
    @classmethod
    def count_books(cls):
        print("Total books:", cls.total_books)


# MAIN PROGRAM

library = Library()


library = Library()

while True:

    print("\n1. Add Book")
    print("2. Display Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Count Books")
    print("7. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        id = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author: ")

        b = Book(id, name, author)
        library.add_book(b)

    elif choice == 2:
        library.display_books()

    elif choice == 3:
        name = input("Enter Member Name: ")
        m = StudentMember(name)
        m.display()

    elif choice == 4:
        id = int(input("Enter Book ID: "))

        try:
            library.issue_book(id)
        except Exception as e:
            print(e)

    elif choice == 5:
        id = int(input("Enter Book ID: "))
        library.return_book(id)

    elif choice == 6:
        Library.count_books()

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Wrong Choice!")

