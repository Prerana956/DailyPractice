class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, data, priority):

        newnode = Node(data, priority)

        if self.front is None or priority < self.front.priority:
            newnode.next = self.front
            self.front = newnode

        else:
            current = self.front

            while current.next and current.next.priority <= priority:
                current = current.next

            newnode.next = current.next
            current.next = newnode

    def dequeue(self):

        if self.front is None:
            print("Queue is empty")
            return

        print("Deleted:", self.front.data)
        self.front = self.front.next

    def peek(self):

        if self.front:
            print("Front:", self.front.data)
        else:
            print("Queue is empty")

    def display(self):

        current = self.front

        while current:
            print(current.data, "Priority:", current.priority)
            current = current.next


pq = PriorityQueue()

while True:

    print("\n1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit")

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
        pq.display()

    elif ch == 5:
        break