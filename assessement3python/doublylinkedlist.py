
# DOUBLY LINKED LIST

# NODE CLASS
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# DOUBLY LINKED LIST CLASS
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # INSERT AT BEGINNING
    def insert_beginning(self, data):
        newnode = Node(data)

        if self.head == None:
            self.head = newnode
        else:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode

        print("Inserted successfully!")

    # INSERT AT END
    def insert_end(self, data):
        newnode = Node(data)

        if self.head == None:
            self.head = newnode
        else:
            current = self.head

            while current.next != None:
                current = current.next

            current.next = newnode
            newnode.prev = current

        print("Inserted successfully!")

    # INSERT AT POSITION
    def insert_position(self, data, pos):
        if pos == 1:
            self.insert_beginning(data)
            return

        newnode = Node(data)
        current = self.head

        for i in range(pos - 2):
            if current == None:
                print("Invalid position!")
                return
            current = current.next

        if current == None:
            print("Invalid position!")
            return

        newnode.next = current.next
        newnode.prev = current

        if current.next != None:
            current.next.prev = newnode

        current.next = newnode
        print("Inserted successfully!")

    # DELETE FROM BEGINNING
    def delete_beginning(self):
        if self.head == None:
            print("List is empty!")
            return

        self.head = self.head.next

        if self.head != None:
            self.head.prev = None

        print("Deleted successfully!")

    # DELETE FROM END
    def delete_end(self):
        if self.head == None:
            print("List is empty!")
            return

        current = self.head

        if current.next == None:
            self.head = None
        else:
            while current.next != None:
                current = current.next

            current.prev.next = None

        print("Deleted successfully!")

    # DELETE AT POSITION
    def delete_position(self, pos):
        if self.head == None:
            print("List is empty!")
            return

        if pos == 1:
            self.delete_beginning()
            return

        current = self.head

        for i in range(pos - 1):
            if current == None:
                print("Invalid position!")
                return
            current = current.next

        if current == None:
            print("Invalid position!")
            return

        current.prev.next = current.next

        if current.next != None:
            current.next.prev = current.prev

        print("Deleted successfully!")

    # DISPLAY
    def display(self):
        current = self.head

        if current == None:
            print("List is empty!")
            return

        while current != None:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")

    # COUNT
    def count(self):
        current = self.head
        total = 0

        while current != None:
            total += 1
            current = current.next

        print("Total nodes:", total)


# MAIN PROGRAM
dll = DoublyLinkedList()

while True:
    print("\n1.Insert Beginning")
    print("2.Insert End")
    print("3.Insert Position")
    print("4.Delete Beginning")
    print("5.Delete End")
    print("6.Delete Position")
    print("7.Display")
    print("8.Count")
    print("9.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        data = input("Enter data: ")
        dll.insert_beginning(data)

    elif ch == 2:
        data = input("Enter data: ")
        dll.insert_end(data)

    elif ch == 3:
        data = input("Enter data: ")
        pos = int(input("Enter position: "))
        dll.insert_position(data, pos)

    elif ch == 4:
        dll.delete_beginning()

    elif ch == 5:
        dll.delete_end()

    elif ch == 6:
        pos = int(input("Enter position: "))
        dll.delete_position(pos)

    elif ch == 7:
        dll.display()

    elif ch == 8:
        dll.count()

    elif ch == 9:
        break

    else:
        print("Invalid choice!")
