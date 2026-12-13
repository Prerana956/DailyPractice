class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def create(self):
        temp = None
        a = int(input("Enter you input:"))
        new_node = Node(a)
        if self.head == None:
            self.head = new_node
        else:
            temp.next = new_node
    def display(self):
        temp = self.head
        while            
        temp = temp.next

