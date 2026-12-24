
class Queue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # 1. Enqueue
    def enqueue(self, data):
        if self.rear == self.size - 1:
            print("Queue is full")
        else:
            if self.front == -1:
                self.front = 0

            self.rear += 1
            self.queue[self.rear] = data
            print("Element inserted")

    # 2. Dequeue
    def dequeue(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Deleted element:", self.queue[self.front])

            if self.front == self.rear:
                self.front = -1
                self.rear = -1
            else:
                self.front += 1

    # 3. Peek
    def peek(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[self.front])

    # 4. Display
    def display(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            for i in range(self.front, self.rear + 1):
                print(self.queue[i], end=" ")
            print()

    # 5. Count
    def count(self):
        if self.front == -1:
            print("Total elements: 0")
        else:
            print("Total elements:", self.rear - self.front + 1)


# Main program
size = int(input("Enter queue size: "))
q = Queue(size)

while True:
    print("\n----- LINEAR QUEUE MENU -----")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Count")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        q.enqueue(data)

    elif choice == 2:
        q.dequeue()

    elif choice == 3:
        q.peek()

    elif choice == 4:
        q.display()

    elif choice == 5:
        q.count()

    elif choice == 6:
        print("Program ended!")
        break

    else:
        print("Invalid choice!")
