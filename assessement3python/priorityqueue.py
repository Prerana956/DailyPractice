#priority queue:-
#Enqueue – inserts according to priority.
#Dequeue – removes the highest-priority element.
#Peek – displays the next element


# PRIORITY QUEUE

class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class priorityQueue:
    def __init__(self):
        self.front = None

    # ENQUEUE (INSERT)
    def enqueue(self, data, priority):
        new_node = Node(data, priority)

        if self.front == None:
            self.front = new_node

        elif priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node

        else:
            current = self.front

            while current.next != None and priority >= current.next.priority:
                current = current.next

            new_node.next = current.next
            current.next = new_node

        print("Element added successfully!")

    # DEQUEUE (DELETE)
    def dequeue(self):
        if self.front == None:
            print("Queue is empty!")
            return

        print("Deleted:", self.front.data)
        self.front = self.front.next

    # PEEK
    def peek(self):
        if self.front == None:
            print("Queue is empty!")
        else:
            print("Next element:", self.front.data)
            print("Priority:", self.front.priority)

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
pq = priorityQueue()

while True:
    print("\n1.Insert  2.Delete  3.Peek")
    print("4.Search  5.Display  6.Count  7.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        data = input("Enter data: ")
        priority = int(input("Enter priority: "))
        pq.enqueue(data, priority)

    elif ch == 2:
        pq.dequeue()

    elif ch == 3:
        pq.peek()

    elif ch == 4:
        data = input("Enter data: ")
        pq.search(data)

    elif ch == 5:
        pq.display()

    elif ch == 6:
        pq.count()

    elif ch == 7:
        break

    else:
        print("Invalid choice!")
