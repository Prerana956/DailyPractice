# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Stack class
class Stack:
    def __init__(self):
        self.top = None


    # 1. Push operation
    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top #storing previous top in next of newnode
        self.top = new_node #making newnode as top

        print(data, "inserted into stack")
        #when we add new element to top of stack it is called push. In stack we implement #LIFO last in first out. The last element added to top of stack is 1st element removed #from stack. When we add new element to the stack it is always added at top index. Th top #element which is added we store previous top in next of new top element.
#e.g. If we added 3 elements 7,8,9 when we add new element 9 to top of stack, we store #node 8 in next of node 9 and then add node 9 to top


    # 2. Pop operation
    def pop(self):
        if self.top == None:
            print("Stack is Empty!")
            
        else:
          temp = self.top

          print("Deleted Element:", temp.data)
          del temp  #deletes previous top node

          self.top = self.top.next
          #in pop operation, we move top to element below previous top. e.g. If we have stored elements in order 7,8,9 now top is on node 9. After we pop, top will now point to node 8. We are storing previous top which is node 9 into temp


    # 3. Display operation
    def display(self):

        if self.top == None:
            print("Stack is Empty!")
            

        else:
          temp = self.top

          print("Stack Elements (Top to Bottom):")

          while temp != None:
            print(temp.data)
            temp = temp.next
       #we display only those elements in stack from 1st element to top element but #elements after top location are not considered as part of stack.
#Each time while loop runs we are displaying current value of temp and then moving temp #to next means to node below it and this continues till temp is not None Because we have #stored None in next of bottomost node.
 

    # 4. Reverse String using Stack
    def reverse_string(self, string):
        temp_stack = Stack()

        # Push each character into stack
        for ch in string:
            temp_stack.push(ch)
#if string is abcdef, after this loop, f is on top of stack and e is below it and e is #stored in next of f and d is stored in next of e...


        reversed_string = ""

        # Pop characters to get reversed string
        while temp_stack.top != None:
            reversed_string =reversed_string+str(temp_stack.top.data)
            temp_stack.pop()
#if string is abcdef, then stack stores f at the top. Here characters are popped in #reverse order from f to a and added to reversed_string

        print("Original String:", string)
        print("Reversed String:", reversed_string)
#In reversal, we are using for each loop on string and each time for each loop runs a new #character from string is assigned to ch variable and then we are pushing ch character to #top of stack. After all characters of string are pushed onto stack last character is at #top and 2nd last character below it and 3rd last new 2nd last charcater....
#we are taking extra variable named reversed_string and assigned it empty string. The 2nd #while loop will pop current character from top and convert it to string format using str #function and then concatenate it to the reversed_string current value and store the new #concatenated value back to reversed_string variable. After the 2nd while loop #automatically reversed_string stores reverse of original string


        
# Main Program

s = Stack()

while True:

    print("\n===== STACK OPERATIONS =====")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Reverse String using Stack")
    print("5. Reverse Stack using another Stack")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        value = input("Enter element: ")
        s.push(value)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.display()

    elif choice == 4:

        string = input("Enter a string: ")
        s.reverse_string(string)

    elif choice == 5:
        s.reverse_stack()

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")