
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None
        self.last = None

    # 1. Insert at beginning
    def insert_beginning(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
            self.last = newnode
        else:
            newnode.next = self.head
            self.head = newnode

    # 2. Insert at end
    def insert_end(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
            self.last = newnode
        else:
            self.last.next = newnode
            self.last = newnode

    # 3. Insert at specific position
    def insert_position(self, data, position):
        newnode = Node(data)

        if position == 1:
            self.insert_beginning(data)
            return

        current = self.head
        count = 1

        while current is not None and count < position - 1:
            current = current.next
            count += 1

        if current is None:
            print("Invalid position")
            return

        newnode.next = current.next
        current.next = newnode

        if newnode.next is None:
            self.last = newnode

    # 4. Delete from beginning
    def delete_beginning(self):
        if self.head == None:
            print("List is empty")
        else:
            self.head = self.head.next

            if self.head is None:
                self.last = None

    # 5. Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head == self.last:
            self.head = None
            self.last = None
        else:
            current = self.head

            while current.next != self.last:
                current = current.next

            current.next = None
            self.last = current

    # 6. Delete from specific position
    def delete_position(self, position):
        if self.head == None:
            print("List is empty")
            return

        if position == 1:
            self.delete_beginning()
            return

        current = self.head
        count = 1

        while (current != None and count < position - 1):
            current = current.next
            count += 1

        if current == None or current.next == None:
            print("Invalid position")
            return

        if current.next == self.last:
            self.last = current

        current.next = current.next.next

    # 7. Search an element
    def search(self, value):
        current = self.head
        position = 1

        while current is not None:
            if current.data == value:
                print("Element found at position", position)
                return

            current = current.next
            position += 1

        print("Element not found")

    # 8. Display linked list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # 9. Count nodes
    def count(self):
        current = self.head
        total = 0

        while current is not None:
            total += 1
            current = current.next

        print("Total nodes:", total)



# Main program
ll = LinkedList()

# Creating linked list
n = int(input("Enter number of nodes: "))

for i in range(n):
    data = int(input("Enter data: "))
    ll.insert_end(data)

print("\nLinked List created successfully!")
ll.display()

# Menu-driven operations
while True:
    print("\n----- LINKED LIST MENU -----")
    print("1. Insert at beginning")
    print("2. Insert at end")
    print("3. Insert at specific position")
    print("4. Delete from beginning")
    print("5. Delete from end")
    print("6. Delete from specific position")
    print("7. Search an element")
    print("8. Display linked list")
    print("9. Count nodes")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        ll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        ll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data: "))
        position = int(input("Enter position: "))
        ll.insert_position(data, position)

    elif choice == 4:
        ll.delete_beginning()

    elif choice == 5:
        ll.delete_end()

    elif choice == 6:
        position = int(input("Enter position: "))
        ll.delete_position(position)

    elif choice == 7:
        value = int(input("Enter element to search: "))
        ll.search(value)

    elif choice == 8:
        ll.display()

    elif choice == 9:
        ll.count()

    elif choice == 10:
        print("Program ended!")
        break

    else:
        print("Invalid choice!")