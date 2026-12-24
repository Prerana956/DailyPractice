
# Node class
class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


# Priority Queue class
class PriorityQueue:
    def __init__(self):
        self.front = None

    # 1. Insert element
    def enqueue(self, data, priority):
        newnode = Node(data, priority)

        if self.front is None or priority < self.front.priority:
            newnode.next = self.front
            self.front = newnode

        else:
            current = self.front

            while current.next is not None and current.next.priority <= priority:
                current = current.next

            newnode.next = current.next
            current.next = newnode

        print("Element inserted")

    # 2. Delete element
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Deleted element:", self.front.data)
            self.front = self.front.next

    # 3. Peek
    def peek(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Highest priority element:", self.front.data)

    # 4. Display
    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            current = self.front

            while current is not None:
                print(current.data, "Priority:", current.priority)
                current = current.next

    # 5. Count
    def count(self):
        current = self.front
        total = 0

        while current is not None:
            total += 1
            current = current.next

        print("Total elements:", total)


# Main program
pq = PriorityQueue()

while True:
    print("\n----- PRIORITY QUEUE MENU -----")
    print("1. Insert")
    print("2. Delete")
    print("3. Peek")
    print("4. Display")
    print("5. Count")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = input("Enter data: ")
        priority = int(input("Enter priority: "))
        pq.enqueue(data, priority)

    elif choice == 2:
        pq.dequeue()

    elif choice == 3:
        pq.peek()

    elif choice == 4:
        pq.display()

    elif choice == 5:
        pq.count()

    elif choice == 6:
        print("Program ended!")
        break

    else:
        print("Invalid choice!")
