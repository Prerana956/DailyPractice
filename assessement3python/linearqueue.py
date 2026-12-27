
# LINEAR QUEUE USING LINKED LIST
# Linear Queue: Insert at rear, delete from front.
#fifo first in first out
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # ENQUEUE (INSERT)
    def enqueue(self, data):
        new_node = Node(data)

        if self.front == None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        print("Inserted successfully!")

    # DEQUEUE (DELETE)
    def dequeue(self):
        if self.front == None:
            print("Queue is empty!")
            return

        print("Deleted:", self.front.data)
        self.front = self.front.next

        if self.front == None:
            self.rear = None

    # PEEK
    def peek(self):
        if self.front == None:
            print("Queue is empty!")
        else:
            print("Next element:", self.front.data)

    # SEARCH
    def search(self, data):
        current = self.front

        while current != None:
            if current.data == data:
                print("Found:", current.data)
                return
            current = current.next

        print("Not found!")

    # DISPLAY
    def display(self):
        current = self.front

        if current == None:
            print("Queue is empty!")
            return

        while current != None:
            print(current.data, end=" ")
            current = current.next

    # COUNT
    def count(self):
        current = self.front
        total = 0

        while current != None:
            total += 1
            current = current.next

        print("Total:", total)


# MAIN PROGRAM
q = Queue()

while True:
    print("\n1.Insert  2.Delete  3.Peek")
    print("4.Search  5.Display  6.Count  7.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        data = input("Enter data: ")
        q.enqueue(data)

    elif ch == 2:
        q.dequeue()

    elif ch == 3:
        q.peek()

    elif ch == 4:
        data = input("Enter data: ")
        q.search(data)

    elif ch == 5:
        q.display()

    elif ch == 6:
        q.count()

    elif ch == 7:
        break

    else:
        print("Invalid choice!")
