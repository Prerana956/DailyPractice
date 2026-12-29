class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = newnode
            newnode.prev = current

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")

    def search(self, key):
        current = self.head

        while current:
            if current.data == key:
                print("Element found")
                return

            current = current.next

        print("Element not found")

    def delete(self, key):
        current = self.head

        while current:
            if current.data == key:

                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev

                print("Deleted")
                return

            current = current.next

        print("Element not found")


dll = DoublyLinkedList()

while True:
    print("\n1.Insert 2.Display 3.Search 4.Delete 5.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        data = int(input("Enter data: "))
        dll.insert(data)

    elif ch == 2:
        dll.display()

    elif ch == 3:
        key = int(input("Enter element: "))
        dll.search(key)

    elif ch == 4:
        key = int(input("Enter element: "))
        dll.delete(key)

    elif ch == 5:
        break