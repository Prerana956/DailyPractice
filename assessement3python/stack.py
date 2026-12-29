# Stack follows LIFO – Last In, First Out
# Stack class
class Stack:
    def __init__(self):
        self.stack = []

    # 1. Push
    def push(self, data):
        self.stack.append(data)
        print("Element inserted")

    # 2. Pop
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Deleted element:", self.stack.pop())

    # 3. Peek
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Top element:", self.stack[-1])

    # 4. Display
    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Stack:", self.stack)


# Main program
s = Stack()

while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        s.push(data)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Program ended!")
        break

    else:
        print("Invalid choice!")
